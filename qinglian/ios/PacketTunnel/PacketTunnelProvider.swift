import Foundation
import NetworkExtension
import Network
import Qcore

final class TunnelHost: NSObject, QcoreHostProtocol {
    weak var provider: NEPacketTunnelProvider?
    private let lock = NSLock()
    private let monitor = NWPathMonitor()
    private var current: NWPath?
    init(_ provider: NEPacketTunnelProvider) {
        self.provider = provider; super.init()
        monitor.pathUpdateHandler = { [weak self] path in guard let self = self else { return }; self.lock.lock(); self.current = path; self.lock.unlock() }
        monitor.start(queue: DispatchQueue(label: "qinglian.path"))
    }
    func close() { monitor.cancel() }
    private func snapshot() -> NWPath? { lock.lock(); defer { lock.unlock() }; return current }
    private func selected() -> NWInterface? { let p = snapshot(); return p?.availableInterfaces.first(where: { p?.usesInterfaceType($0.type) == true && $0.type != .loopback }) }
    func interfaceName() -> String { selected()?.name ?? "" }
    func interfaceIndex() -> Int32 { Int32(selected()?.index ?? 0) }
    func interfaceExpensive() -> Bool { snapshot()?.isExpensive ?? false }
    func interfaceConstrained() -> Bool { snapshot()?.isConstrained ?? false }
    func configureTunnel() throws {
        guard let provider = provider else { throw ClientError(code: "I-TUN") }
        let settings = NEPacketTunnelNetworkSettings(tunnelRemoteAddress: "127.0.0.1")
        settings.mtu = 1400
        let ipv4 = NEIPv4Settings(addresses: ["172.19.0.1"], subnetMasks: ["255.255.255.252"]); ipv4.includedRoutes = [.default()]; settings.ipv4Settings = ipv4
        let ipv6 = NEIPv6Settings(addresses: ["fdfe:dcba:9876::1"], networkPrefixLengths: [126]); ipv6.includedRoutes = [.default()]; settings.ipv6Settings = ipv6
        let dns = NEDNSSettings(servers: ["172.19.0.2"]); dns.matchDomains = [""]; dns.matchDomainsNoSearch = true; settings.dnsSettings = dns
        let semaphore = DispatchSemaphore(value: 0); var failed = false
        provider.setTunnelNetworkSettings(settings) { error in failed = error != nil; semaphore.signal() }
        guard semaphore.wait(timeout: .now() + 15) == .success, !failed else { throw ClientError(code: "I-TUN") }
    }
}

actor TunnelSession {
    let provider: PacketTunnelProvider
    let host: TunnelHost
    private var api: PanelAPI?
    private var core: QcoreEngine?
    private var lease: Task<Void, Never>?
    private var stopped = false
    private var revision = ""
    private var quota: JSON = [:]
    private var phase = "connecting"
    init(_ provider: PacketTunnelProvider, host: TunnelHost) { self.provider = provider; self.host = host }
    private func check() throws { if stopped || Task.isCancelled { throw CancellationError() } }
    private func nodeRevision(_ profile: JSON, accelerated: Bool) -> String {
        let base = String(describing: profile["revision"] ?? "")
        return base + (accelerated ? ":" + String(describing: (profile["acceleration"] as? JSON)?["revision"] ?? "") : "")
    }
    func start(_ input: TunnelStart) async throws {
        do {
            try input.bootstrap.validate()
            guard input.device.range(of: "^[0-9a-f]{64}$", options: .regularExpression) != nil else { throw ClientError(code: "I-DEVICE") }
            for _ in 0..<40 { if !host.interfaceName().isEmpty { break }; try await Task.sleep(nanoseconds: 100_000_000) }
            guard !host.interfaceName().isEmpty else { throw ClientError(code: "I-NETWORK") }; try check()
            let api = PanelAPI(input.bootstrap, device: input.device, token: input.token); self.api = api
            try await api.begin(); try check()
            var profile: JSON = [:]
            for _ in 0..<20 {
                profile = try await api.current("profile", body: ["labHy2":false,"cdnCompatibility":true]); try check()
                if profile["ready"] as? Bool == true { break }; try await Task.sleep(nanoseconds: 1_000_000_000)
            }
            let config = try NodeConfig.build(profile, accelerated: input.accelerated, rule: input.rule, resources: Bundle.main.resourceURL!)
            revision = nodeRevision(profile, accelerated: input.accelerated)
            let work = FileManager.default.temporaryDirectory.appendingPathComponent("qinglian-" + UUID().uuidString)
            try FileManager.default.createDirectory(at: work, withIntermediateDirectories: true, attributes: [.protectionKey:FileProtectionType.completeUntilFirstUserAuthentication, .posixPermissions:0o700])
            var error: NSError?
            guard let engine = QcoreNewEngine(host, work.path, &error) else { throw ClientError(code: "I-CORE") }; core = engine
            try await Task.detached { try engine.start(config) }.value; try check()
            let token = input.token ?? api.guest ?? ""
            let speed = input.bootstrap.origin.appendingPathComponent((input.token == nil ? "guest" : "exports") + "/speed").absoluteString + "?bytes=1"
            try await Task.detached {
                var error: NSError?
                guard QcoreVerify(speed, token, input.device, input.bootstrap.caPem ?? "", &error) else { throw ClientError(code: "I-VERIFY") }
            }.value
            try check(); phase = "connected"; quota = (try? await api.current("quota")) ?? [:]
            lease = Task { [weak self] in
                var failures = 0
                while !Task.isCancelled {
                    do { try await Task.sleep(nanoseconds: 15_000_000_000) } catch { return }
                    guard let self = self else { return }
                    do { try await self.renew(input); failures = 0 }
                    catch { failures += 1; if failures >= 3 { await self.failed(); return } }
                }
            }
        } catch { await stop(); throw error }
    }
    private func renew(_ input: TunnelStart) async throws {
        try check(); guard let api = api else { throw ClientError(code: "I-LEASE") }
        let p = try await api.current("profile", body: ["labHy2":false,"cdnCompatibility":true]); try check()
        guard p["ready"] as? Bool == true, revision == nodeRevision(p, accelerated: input.accelerated) else { throw ClientError(code: "I-LEASE") }
        quota = try await api.current("quota")
        if input.token == nil, (quota["remainingBytes"] as? Int64 ?? 1) <= 0 { throw ClientError(code: "I-LEASE") }
    }
    private func failed() async { provider.cancelTunnelWithError(ClientError(code: "I-LEASE")); await stop() }
    func stop() async {
        stopped = true; phase = "stopped"; lease?.cancel(); lease = nil
        let engine = core; core = nil; await Task.detached { engine?.close() }.value
        if let api = api { await api.end() }; api = nil; host.close()
    }
    func snapshot() -> Data? { try? JSONSerialization.data(withJSONObject: ["phase":phase,"quota":quota]) }
}

final class PacketTunnelProvider: NEPacketTunnelProvider {
    private var session: TunnelSession?
    private var startup: Task<Void, Never>?
    override func startTunnel(options: [String: NSObject]?, completionHandler: @escaping (Error?) -> Void) {
        guard let text = options?["request"] as? NSString, text.length <= 131072, let data = (text as String).data(using: .utf8), let input = try? JSONDecoder().decode(TunnelStart.self, from: data) else { completionHandler(ClientError(code: "I-SIGN")); return }
        let s = TunnelSession(self, host: TunnelHost(self)); session = s
        startup = Task {
            do { try await s.start(input); completionHandler(nil) }
            catch { completionHandler(error is CancellationError ? ClientError(code: "I-CANCEL") : (error as? ClientError ?? ClientError(code: "I-CORE"))) }
        }
    }
    override func stopTunnel(with reason: NEProviderStopReason, completionHandler: @escaping () -> Void) {
        startup?.cancel(); startup = nil
        let s = session; session = nil
        Task { await s?.stop(); completionHandler() }
    }
    override func handleAppMessage(_ messageData: Data, completionHandler: ((Data?) -> Void)? = nil) {
        guard messageData == Data("status".utf8) else { completionHandler?(nil); return }
        let s = session; Task { completionHandler?(await s?.snapshot()) }
    }
}
