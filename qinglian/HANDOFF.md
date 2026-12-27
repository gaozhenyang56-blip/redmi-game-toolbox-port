# 账号周导出额度管理与独立代理侧栏已部署

生产4eebc3d，公开30dc22e；完整52053304910成功。账号页 /xui/qinglian/manage/accounts 新增“修改导出额度”：按账号设置每周上限（MiB），0暂停新导出，恢复默认256GiB；跨周保留。降低至已分配量以下时剩余显示0，不改已有节点、实际用量、主连接或访客预算。新增独立额度表与管理员变更审计，HTTPS同源owner权限，App令牌不能修改；导出分配与额度修改沿用同一锁，事务保存设置和审计。

生成代理已移到 /xui/qinglian/manage/proxies ，同时加入 x-ui 左侧栏及轻连页面导航；节点列表“查看/导出”跳转独立页。完整Go race、七协议原生验证、真实Chromium额度编辑/恢复默认和代理流程通过。线上临时账号验证2MiB上限、超额拒绝、降低到1MiB仍保留2MiB已分配与原节点、提高额度及恢复默认；测试账号/节点/额度和审计记录已清理。原账号、非递减计数、入站及各网站/API入口保持；root私有备份 /root/qinglian-forward-proxies-mxo7os_x。公开源码已同步，不含生产SSH或部署辅助。下一次部署先只读刷新精确二进制/引擎摘要守卫。

# 面板 SOCKS5 / HTTP 代理生成已部署

入口 https://gaozy.tech/xui/qinglian/manage/nodes ，新增“生成代理 / 独立节点”：选择已启用、已完成告知的账号、七种协议之一、额度 MiB 与备注，生成后查看认证字段、复制链接或下载 JSON。SOCKS5 强制用户名/密码且只支持 TCP；HTTP 强制认证、支持 HTTPS CONNECT；这两种代理连接本身不加密，不经普通 CDN。原 VMess/VLESS/Trojan/Shadowsocks/HY2、256GiB/周分配、7天有效期、撤销不返还、容量、真实统计与告知边界保留。未改 App 主连接支持或客户端版本。

生产3c76ef1，完整51959023300成功：完整 Go race/权限/幂等/额度/凭据隔离、七协议原生传输与生命周期、新代理认证/私网ACL/HTTPS CONNECT、Chromium 生成/失败重试/隐藏凭据/下载/撤销/小屏均通过。公网真实 SOCKS5/HTTP 已用一次性告知账号验证，测试账号与节点已清理；原账号/入站参数/非递减计数、原网站入口和双 IP API、其他服务身份检查通过。只更新并重启 x-ui 与导出守护，root私有备份/root/qinglian-forward-proxies-6r5wnkcr。HTTP URL 日志仅提取域名，不存路径、查询或 URL 凭据。

原维护分支已从远端删除，已从准确3db3509恢复为 codex/qinglian-panel-forward-proxies；最初 codex/qinglian-vpn-handoff 的 a33f92b 已过时。后续继续用新维护分支，不能以旧覆盖层覆盖 /panel、/music、/dsh、/tgweb。公开代码同步不含生产 SSH/部署辅助或主机绑定。详情见[verification/FORWARD_PROXIES.md](verification/FORWARD_PROXIES.md)与[server/FORWARD_PROXIES.md](server/FORWARD_PROXIES.md)。

# Telegram Web K 的 /tgweb 入口已上线（2026-12-03，北京时间）

用户要求从 gaozy.tech/tgweb 使用 Telegram Web，并明确地址栏始终保持该路径。已部署 https://gaozy.tech/tgweb/ ，只补齐尾斜杠，不跳转子域名、不改 DNS。固定 Web K 源码、子路径/PWA与主线程/Worker/文件 MTProto 路由，独立 loopback9187/tgweb.service，经现有 x-ui Host/SNI 边界转发；保留全部已有项目路由和原 IP API。

生产79f66bb，完整47138985722成功：固定 SSH 预检、网页构建/类型与定向测试、真实 Chromium 二维码/Worker/资源/IndexedDB、网关边界测试、完整 x-ui race/build、原服务和双 IP API 边界、公开 CDN 10 路 WebSocket101均通过。独立 Cloud Chromium 公网严格 TLS 验证二维码、/tgweb/ Worker、零缺失资源和地址栏通过。root私有回滚备份/root/tgweb-before-djeax0m3；未修改账号/配额/证书和其他项目，按需重启 x-ui 与新网关。

尚未登录真实账号或验证消息/文件/推送/通话，已请用户自行登录实测，不能称所有功能已验收。WebRTC 媒体另走连接，若受限需要独立 TURN/媒体方案；HTTP 反代不能保证。用户拒绝子域名，因此保留共享 origin 的浏览器存储边界。源码及 GPL 可从 /tgweb/source.tar.gz、LICENSE.txt、SOURCE.txt 获取。后续先读[verification/TGWEB_20261203.md](verification/TGWEB_20261203.md)与[tgweb/README.md](tgweb/README.md)；工作流 push 只读预检，手动 build/deploy 区分，重部署前刷新精确旧二进制摘要守卫，不强制旧覆盖层覆盖其他项目。不修改任何客户端版本。

# Windows preview11 可选跳过启动连通性检测已推送（2026-12-03，北京时间）

用户要求Windows连接“不检查是否超时”的可选项，并要求面板推送。连接页新增“跳过连接可用性检测（不因检测超时中断）”，默认关闭、settings.json保存skipConnectionCheck，启动快照、忙时禁用。开启后兼容/HY2、系统代理/TUN都跳过启动网络探测（含TUN后第二次），显示“已启动 · 未验证链路”；不保证线路可达或加速。节点获取/API截止、TLS验证、核心/端口、UAC/TUN、取消与配额续租仍执行。Ubuntu共享钩子默认保持验证，没有其他端新开关/版本变更。

维护产品bf8524b，公开0c1f0a7。46989910453第二轮完整成功：新选项与Qt持久化/状态、平台/DPAPI、PID/PAC/五协议/IPv4/IPv6、原服务器四路4MiB计量、安装包、打包后浏览器/商店应用启动、升级/安装/卸载/Release通过。首轮高性能节点获取P-PROFILE，相同代码重跑全部通过，未跳过门禁。公开Desktop46989920722、Android/面板46989920698成功，本地Ubuntu共享运行时35项通过。

原面板发布46992237212成功，manifest为1.0.0-preview11，严格CDN完整下载大小/SHA256/资源检查通过。安装版和免安装版皆从关于→检查更新下载，断开后确认重启，再在连接页手动勾选；这属于程序更新，不能仅以UI热配置实现。没有重启/部署服务器或改原UI发布、节点/账号/配额。

下载与摘要见[verification/WINDOWS_SKIP_CONNECTION_CHECK_20261203.md](verification/WINDOWS_SKIP_CONNECTION_CHECK_20261203.md)。下一Windows至少preview12；该选项不能冒充已验证网络，不得把它用来弱化CI发布验证。

# iOS preview1 已交付待证书重签 IPA

用户要求iPhone版、IPA和证书签名教程，确认使用已有签名服务。首版iOS17+原生SwiftUI与Packet Tunnel，独立版本1.0.0-preview1/build1，不改其他三端版本/签名。兼容VMess/VLESS/Trojan/Shadowsocks、保守HY2、规则/全局、原生材质、账号/访客/Keychain、服务器导入与内置原面板。首版边界见ios/README.md；没有任意App分流/代码热更新/激进双HY2/按需自动连接/应用内导出。不得宣称已在用户真机签名或联网。

维护产品3e93e33，完整46318792968成功：Swift和原生核心测试、真实loopback CONNECT与严格TLS、五协议配置、设备/模拟器编译、完整IPA检查及Release。公开产品02cf0bd，原生公开46318798733成功，源码/签名文档/内置补充已同步。原服务器仅通过现有固定SSH读取App bootstrap与公开CA，没有部署服务器或更改账号/节点/配额。

下载：https://github.com/gaozhenyang56-blip/redmi-game-toolbox-port/releases/tag/qinglian-ios-v1.0.0-preview1 ，IPA18,699,233字节，SHA256 ce67f6e6e3408212b47d96bae7c0fc253fec5900eea43b46a685ad6563449040。完整下载/CRC/两个arm64可执行文件和权限/NE扩展/大陆规则/无签名私钥均已复核。公开源码仓库链接原始Release；额外镜像上传401未成功，不得说已镜像发布。

iOS需用户服务方为主App和.PacketTunnel提供同团队、匹配Bundle ID且包含packet-tunnel-provider的两份描述文件，再使用已有.p12签名。只有普通通配符描述文件不够，工具不能补缺失权限；不索取私钥到Git，不生成新的Apple发行证书。ios/SIGNING.md提供服务方和本地macOS流程，resign.py校验证书/到期/能力并保留可执行权限，无AppGroups额外依赖。下一iOS至少preview2/build2；详情verification/IOS_PREVIEW1_CHECKS.md。

# Windows preview10 已修复 WindowsApps Codex 直连启动并推送（2026-11-29，北京时间）

用户确认选择 WindowsApps 商店版 Codex；旧启动器直接 Popen 受保护 EXE 且隐藏 OSError，出现“操作失败，请检查连接”。未取得本机原始 WinError，不能宣称具体拒绝码已证实。现按固定包名查询当前用户已注册应用，通过 Windows IApplicationActivationManager 启动当前版本并传递原 PAC/禁用QUIC参数；普通EXE处理PyInstaller DLL目录干扰。失败显示固定 B-* 分类及数值码。无WindowsApps权限修改、无浏览器提权、无TLS/ECH/沙箱放宽。

维护产品07a3a13及测试修正bde905a，公开main9f67ee0。快速Windows注册MSIX真实激活及参数/PID验证46233379431通过；完整发布46233616386成功，包含新增打包后真实注册应用启动及原全套PID/TUN/平台/五协议/GUI/生产CDN四路4MiB/更新/安装/卸载验收。首轮旧提示文字断言失败已修正后重跑，未跳过检查。公开Desktop46233598799与Android/面板46233598833最终成功。

原面板推送46234131061成功，manifest为1.0.0-preview10，严格CDN完整下载大小/SHA256/资源哈希通过。关于→检查更新，断开后下载并确认重启，再连接TUN；完全退出旧Codex，然后“为TUN浏览器直连启动”，原选择路径可保留，自动定位当前注册版本。实际用户本机仍需复试。下一Windows版本至少preview11。文件、摘要与边界见[verification/WINDOWS_STORE_LAUNCH_20261129.md](verification/WINDOWS_STORE_LAUNCH_20261129.md)。

# Windows preview9 已修复授权后 S-NETWORK 并推送（2026-11-29，北京时间）

用户反馈 preview8 启用浏览器直连、同意 UAC 后 S-NETWORK。真实 Windows 诊断 46095018149 复现 WinINet 刷新改写 AutoDetect，旧全字典比较误判代理被其他软件修改。修复后 46095232285 真实注册表切换/恢复及已发布引擎启动通过；仅兼容正常 AutoDetect 镜像变化，地址/PAC/启用/绕行等仍检查，真实外部配置保留。新增安全固定启动错误码，并把 TUN 后验证错误归回 VERIFY。

preview9 已发布并推送（代码110ce2b，公开main74d6db4）。46095381475 最终完整成功，包含新增打包后浏览器模式真实注册表/同守护恢复/包内引擎启动回归，以及原 Windows 全套平台、协议、GUI、IPv4/IPv6、真实 CDN 四路计量、更新、安装/卸载。46231259813 原面板导入与完整 CDN 下载的大小/SHA256/资源校验成功，未重启服务器或改账号节点。首次临时高性能 HY2 profile 分配未通过，原代码复测全部通过，未跳过门禁。公开各端最终 CI 成功。

用户操作：关于→检查更新，断开后下载并重启；重新连接 TUN。浏览器直连保持原方案，需完全退出 Codex 后用“为 TUN 浏览器直连启动”。用户本机复测待确认，不夸大已现场验收。下一 Windows 版本至少preview10；原 Android/Ubuntu 版本不变。详见 [verification/WINDOWS_SNETWORK_20261129.md](verification/WINDOWS_SNETWORK_20261129.md)。

# Windows preview8 已发布并通过面板推送（2026-11-28，北京时间）

用户要求为 Windows Codex 侧边浏览器自动抓 PID 直连，并授权开发和推送。现已发布 `qinglian-windows-v1.0.0-preview8`，安装版/免安装版均支持原程序更新器；46093062948 完整 Windows 验收成功，46093598448 已从官方 Release 导入原面板并验证真实 CDN 完整 ZIP 的大小/SHA256/资源哈希。维护发布源码 b7f4a6a，公开 main e4f7891（四端 CI 全绿）。服务器程序/节点/账号/原界面发布配置保留；不需要重新部署 x-ui。

使用：关于页检查更新、断开 VPN 后下载重启；开启 TUN，在 ChatGPT 页勾选浏览器直连并重连，完全退出旧 Codex，选择 WindowsApps 的 ChatGPT.exe，点击“为 TUN 浏览器直连启动”。普通网页 DIRECT，OpenAI 和登录相关域名继续代理；PID 自动跟随网络服务重启，无需用户填写。默认关闭，既有实例可能忽略启动参数，不能把整组 ChatGPT.exe 或固定 PID 放行。

最终设计为固定本地 PAC + TUN 连接四元组/PID/用户/安装路径/同映像父进程精确 PAC 参数识别。TUN 就绪后才临时关闭本用户系统代理，保留同一恢复守护；PAC 加载后才放行，未知进程继续代理。“恢复全部代理”关闭已有直连连接，新连接走代理；保留 ECH、TLS 验证及沙箱，无 TLS 首包解密或浏览记录。Go 引擎使用固定 Go1.23.12 构建并在构建/提权前校验摘要，保留所有旧 TUN IPC/权限/清理边界。不能仅用 UI 热配置推送这项程序逻辑。

Windows 原生 PID/父进程、隔离 TUN 物理直连/其他 PID 代理/恢复、PAC JS、五协议、GUI、IPv4/IPv6、真实 CDN 四条计量路径、打包更新/安装/卸载通过；用户本机 Codex 和移动现场效果仍需确认。细节与可下载文件见 [verification/WINDOWS_BROWSER_PID_20261128.md](verification/WINDOWS_BROWSER_PID_20261128.md)。下一 Windows 版本至少 preview9，Android 版本不变。

# Clash 订阅已上线，服务器旧临时目录已清理（2026-11-26，北京时间）

用户要求面板节点列表一键生成 Clash 订阅、链接与二维码，并在完成后清理服务器。现已上线 https://gaozy.tech/xui/qinglian/clash ：入站列表顶部全选一键生成，每行操作只导出该入站；可多选、命名、传统 Clash / Mihomo、可选 HY2、本地二维码 / PNG、YAML 下载及撤销。链接令牌仅保存摘要，限 owner 的 HTTPS 同源管理；刷新时重查入站归属、停用、到期及额度，不改节点凭据或计数。传统 Clash 不支持 VLESS/HY2，界面明确排除原因；这些协议使用 Mihomo，不承诺所有旧内核支持所有协议。

公开 main `03c4ce7` 已同步，Android、面板、Windows、Ubuntu CI 全部成功。本次为面板功能，无需发布新客户端安装包；AI 开发说明保留。生产最终代码 `181fad4`，部署 45653223014 全部成功，包含真实订阅创建/拉取/核心加载/撤销、HTTPS owner SSH、诊断和 CDN WSS / HY2 原生数据传输，原配置与计数保持。

第一次安装发现旧维护分支缺少另一分支已部署的 DSH 路由，已通过 45652816477 先恢复旧程序，再从 `codex/dsh-deploy-20261115` 原样合入 DSH gateway 及测试后重新部署。现 `/panel/` 200、`/dsh/` 401（原认证门）保持，并成为升级门禁。今后任何分支全量重建 x-ui 前必须合并最新覆盖层，不能覆盖 DSH/聚合面板/Clash 路由；通用公开仓库不包含这台服务器专属的 DSH 集成。

清理 45654288916 删除 18 天前旧维护临时目录 33,075,200 字节（约 31.5 MiB），错误 0，剩余约 2.05 GiB；账号、节点、永久历史、PKI、root 私有备份、6 份回滚程序和其他项目保留。备份已加密上传；清理后入口复核通过。详见 [verification/CLASH_SUBSCRIPTIONS_20261126.md](verification/CLASH_SUBSCRIPTIONS_20261126.md)、[server/CLASH_SUBSCRIPTIONS.md](server/CLASH_SUBSCRIPTIONS.md)。

# 原内置VPN节点到期已恢复（2026-11-19，北京时间）

用户轻连取节点失败、v2rayNG read/io closed pipe，未换服务器。已确认当前App与原bootstrap共用inbound1于11月17日22:15到期被停用，额度未满，API/数据库/worker服务本身正常。44547290854通过面板正常owner API仅恢复该节点enable=true、expiryTime=0（长期有效），保留1TiB总额、既有用量、原凭据/端口/伪装及其他节点/账号/导出7天规则。root私有一致性快照保留于/root/qinglian-parent-expiry-*；未重启HTTPS前端或其他项目。

44547519452真实CDN兼容、HY2、冻结APK原内置VMess三条路径均传输成功，访客原计量/配额/停止通过；用户手机网络现场仍待重连确认。无需新包或换订阅。新维护工作流默认预检，显式apply且仅过期/未耗尽/绑定owner节点才允许恢复，不能用来覆盖耗尽额度或手动停用策略。详见verification/PARENT_EXPIRY_20261119.md。

# HelloTik 视频解析插件取消大小上限（2026-11-16，北京时间）

用户明确要求移除服务器AstrBot视频解析插件上传大小限制。实际目标为/opt/astrbot/data/plugins/astrbot_plugin_hellotik_video，原配置max_video_mb=50且main.py硬夹1～50MiB，quality.py元数据筛选和client.py响应头/流式下载也有大小拦截。已设max_video_mb=0并统一定义0不限大小；正数支持自定义上限且不再强夹50。配置schema默认和描述同步修改，保留MP4完整性检查、流式落盘、URL/DNS校验、超时及失败清理；不修改QQ平台自身限制或其他插件。

工作流43766953582完整成功：真实下载函数在受控测试流中写入51MiB（含Content-Length和无Content-Length两种）；正数上限与不完整文件清理、100MiB自定义配置、原清晰度选择不因大小降级、MP4检查调用均通过。测试不调用外网下载或向QQ发送消息，不代表真实QQ超大文件上传现场验收。AstrBot已重启加载插件，管理界面健康、max_video_mb=0、其他插件配置和其他服务进程保持。

部署前在/root/hellotik-video-size-*保留root私有原main.py/client.py/quality.py/schema及配置备份。第一次43766644558的45秒启动验证窗口不足，自动回滚；只读诊断确认服务和6185端口正常后，加入预检并延长有界启动验证，最终成功。部署工具位于qinglian/video-size，工作流.github/workflows/qinglian-video-size.yml；原生产配置和密钥不进Git或日志。代码5ea419d/3a73640。

# DeepSeek Harness 已接入服务聚合面板（2026-11-15）

用户确认同机新增项目并提供入口 https://gaozy.tech/dsh 。SSH扫描确认dsh.service为DeepSeek Harness Web UI，本机127.0.0.1:3080，进程名MainThread且匿名HTTP401，旧自动发现会漏掉。已显式注册到server-hub采集器，提供DeepSeek Harness卡片、正确HTTPS入口、真实状态/内存/运行时长/响应时间及需登录标记；3080仍只监听本机。

仅更新/opt/server-hub/collector.py并刷新采集服务，未重启DSH、x-ui、聚合面板或其他项目；原9个项目与私有配置/认证密钥保持。root私有旧采集器备份位于/root/server-hub-projects-*。第一次部署43690042512接口验证超时后自动回滚；增加有界30秒验证等待及安全阶段诊断后，43690386578完整成功：8项测试、真实聚合面板登录/状态/退出、10个项目、新DSH健康且需登录、原服务进程和配置不变、公共HTTPS面板与受保护DSH入口均通过。一次成功样本内存约288MiB、响应200ms，仅代表采集当时状态。

维护入口为.github/workflows/qinglian-hub-projects.yml，仅部署采集器；修改采集器时避免误触旧全量hub部署来替换现有域名路由二进制。代码2c8989c/67e7739。只读扫描脚本也增加了新服务的安全元数据与面板项目对照，不输出环境变量、密码、模型API密钥或原始配置。

# 服务聚合面板 9178 与 /panel 已上线（2026-11-08 UTC）

用户确认沿用原仓库 `redmi-game-toolbox-port` 的 `codex/qinglian-routing-and-presence` 分支维护聚合面板；独立公开 `qinglian-vpn` 仓库没有原服务器 Actions Secrets，未将生产凭据迁入该仓库。

鲸屿服务聚合面板从5246迁移至9178，域名入口为 https://gaozy.tech/panel （308到/panel/）。沿用现有OpenList账号和会话密钥；静态资源、登录、状态API、退出均支持/panel/前缀。域名现有x-ui HTTPS处理器只对已验证Host/SNI的/panel路径反代至固定127.0.0.1:9178；IP入口的App API白名单、原VPN管理路径不变。HTTPS会话Cookie为Secure/HttpOnly、Path=/panel/；反代使用已规范化的客户端地址进行登录限流。

部署42453857698的服务器端检查通过：9178监听、旧5246关闭、真实HTTPS账号登录/状态/退出、两原IP端口App API、原配置/入站/累计计数、其他项目服务进程均保持。部署前在服务器/root/server-hub-routing-*保留root私有备份，包含原程序、聚合面板代码与配置、SQLite一致性快照、PKI、私有配置及服务设置；安装检查失败自动恢复原程序和面板文件。原x-ui与聚合面板已按需重启，其他项目服务未重启。

该次工作流的最后公网探测因默认Python User-Agent被Cloudflare返回403而标红，服务器安装成功且没有回滚；已修复为项目既有Qinglian-Deploy/1.0标识，没有降低Cloudflare策略。只读公网验证42454177993成功；独立公网9178/health和/panel/均200，真实Chromium手机/桌面页面、静态资产、重定向、未登录API401通过。7项Python测试、完整Go race与程序构建、本地浏览器登录/导航/退出均通过。没有宣称用户设备现场VPN验收。

维护工作流 `.github/workflows/qinglian-server-hub.yml` 提供deploy和verify两种手动模式；verify只检查公网入口，不会重新部署或重启服务器。源码部署d2a2c50，探测修正f12cdff。

# 独立公开仓库已上传并标明 AI 开发（2026-11-07 UTC）

用户创建并授权新仓库后，已上传独立白名单源码至 https://github.com/gaozhenyang56-blip/qinglian-vpn ，main，当前42d5909。新仓库不含原Git历史、生产资产、签名私钥或旧服务器维护绑定；后续公共客户端/面板开发优先使用 /workspace/qinglian-vpn。用户追加要求“注明AI开发”，已在公开首页和导出模板注明主要由OpenAI Codex（AI）依维护者需求开发，第三方保留原作者和许可证；仓库About元信息修改403，但README已成功上传，此事不构成发布阻塞，勿再次请求创建仓库。

新仓库独立CI已全部成功：42376522076的Android（未配置服务器的公开开发构建/测试/lint）与面板（原生构建/临时全新安装/API/兼容及HY2 worker/清理）；42376522035的Windows安装包/免安装包/原生及GUI、Ubuntu DEB/原生/GUI均成功。修复的是干净CI所缺的SDK命令工具（显式安装platform-tools/platform35/build-tools35，避免已退休tools包）、GNOME设置schema和Windows cp1252控制台中的CLI中文输出，未改动核心协议或账号策略。最新公开产物是未配置服务器的构建；此前原签名23/桌面7含原内置服务器的交付包仍在/workspace/artifacts/qinglian-vpn，尚未发布GitHub Releases或更新原面板的客户端版本发布。

部署/内置脚本文档：https://github.com/gaozhenyang56-blip/qinglian-vpn/blob/main/qinglian/selfhost/README.md 。代码公开及AI署名已完成，用户不需要再确认开源权限。源码ZIP及校验文件也已更新AI说明。

# 可自定义面板服务器与独立开源工程（2026-11-07 UTC）

三端源码已支持导入/恢复轻连面板服务器配置（非第三方节点），账号和导出重试隔离，内置默认保留。Android23/1.1.14-preview和桌面preview7构建及多平台检查通过；新包尚未发布Release或更新面板。现有服务器面板导出已部署并验证，独立源码构建/临时全新systemd部署检查通过。详见 [verification/SELFHOST_20261107.md](verification/SELFHOST_20261107.md)、[selfhost/README.md](selfhost/README.md)。

GitHub创建新仓库权限403，已请用户创建并授权空仓库qinglian-vpn；独立本地仓库/workspace/qinglian-vpn已准备，不能误称GitHub仓库已创建。用户授权公开源代码，勿再次询问是否公开；上传时只用白名单独立源码，不含原Git历史或生产资产。

# P-NODE 服务恢复与面板分通道测试（2026-11-05 UTC，已部署，手机现场待复测）

用户反馈 Wi-Fi/移动均 P-NODE，但原 v2rayNG 节点可用。42003955171 检查显示独立节点服务 active/running 却没有 worker，临时访客 profile 始终未就绪。42005603298 只重启 qinglian-exports 后恢复节点分配，原账号、配置、凭据和累计计数检查通过；42006186814 随后验证原生 CDN WSS 和独立 HY2 的真实传输、计量、额度及访客停止全部成功。不能据此断言原始异常就是磁盘或 SQLite；旧实现吞掉的触发错误已无法重建。

修复历史存储故障的永久锁存：保持 fail-closed，返回明确 readiness/安全原因码，并以75退出交给现有 systemd Restart=on-failure 重试，不再长时间假活。原账号及域名历史、主节点凭据、导出额度、访客64GiB策略、原 v2rayNG 节点均未重置。手机和桌面无需更新安装包，Android仍22、Windows/Ubuntu仍preview6；下一版仍至少23/7。

面板入口 https://gaozy.tech/xui/qinglian/manage/diagnostics ，也可通过“轻连 App → 连接测试”进入。仅 HTTPS owner 会话及严格同源可启动/取消；App token无权调用；单任务90秒限时。检查存储/API/worker/临时节点分配，并经原生代理实际请求每通道1KiB（另有协议开销），自动停止临时访客，不占用户导出额度。支持全部、兼容、HY2三种测试范围。结果只代表服务器源网络，不是用户手机或移动运营商现场连通性证明。

本地 Go race、真实浏览器启动/轮询/结果及手机宽度、五协议含激进 HY2 原生传输/计量/停止/域名历史、故障恢复退出码和快照恢复夹具均通过。最初部署42008001784在全量备份压缩阶段超时，42009096172备份阶段报错，二者均未进入线上安装。备份改为快速无损压缩、仅用一致性快照代替运行中的数据库及临时日志，并保留完整代码/配置/证书备份范围。失败备份在服务器 /tmp 中可能留有私有临时副本，未作为交付备份使用；成功备份已加密上传。

部署42009666056成功（部署源码dcf02e7e；后续697fec2f仅添加备份恢复测试门禁）。完整加密备份、Go race、Chromium页面、Python worker替换及原生双通道、HTTPS owner真实启动/轮询全部检查项通过、SSH WSS真实PTY、Windows更新接口、Android配置的CDN WSS与独立HY2实际传输全部通过；原配置/节点/计数保留检查通过。未发布新APK或桌面包。请用户在原App断开重连，确认手机现场P-NODE是否消失。

详见 server/DIAGNOSTICS.md 。

# Android22 WSS首次验证与安全原因码（2026-10-31，已发布，手机仍待复测）

用户对443入口的现场反馈为：移动数据仅小概率成功，兼容C-TIMEOUT，加速H-VERIFY。因此不能沿用此前“待确认”描述称现场恢复。独立公网复检41151764117中CDN WSS/原HY2真实传输、计量和访客停止仍通过，不能据此推断该移动出口可达。

发现旧Android初连代理CONNECT/TLS及读取仍为3秒普通预算。Android1.1.13-preview/code22引入明确冷启动模式：新核心或未验证的WS兼容及HY2验证连接/读取均12秒、单次总15秒；普通TCP/正常健康检查仍3秒/总8秒。仅冷WS的1字节验证允许一次可恢复错误重试，沿用原核心、节点、账号/访客，不重新获取节点/分配会话，不改变512KiB通道对照额度（对照不重试）。明确权限/认证/证书/无效响应不重试，不关闭TLS、主机名、响应标记或长度校验，取消/超时仍断开连接。冷标记跟随startCore，成功验证后清除，防止切换核心误用已建立连接的短预算。

Verify原因细分EOF/SOCKET/TLS/PROXY状态，仅从异常类型和两种固定CONNECT错误格式提取安全码；H-VERIFY仍不等于已证实UDP封锁。HY2日志用最多64字符内存窗口连接分段关键词，清理读取缓冲，不记录/上传原文，重启进程隔离旧事件。HY2拥塞/窗口/服务器参数未改，普通CDN仍不代理UDP。

真实JVM HTTP和带原测试CA的HTTPS CONNECT夹具：3.6秒代理建连在新预算成功、普通预算超时；等待HTTP头及CONNECT期间取消、冷1字节有限重试、认证/证书/对照不重试、分段原因码均通过。assembleRelease/testReleaseUnitTest/lintRelease完整成功，117测试零失败/跳过，lint0错误/41原有警告；原签名指纹、包名、版本和全部5个API资产/原CA与21一致。原签名覆盖升级保留Android ID范围和本地状态，Windows/Ubuntu仍preview6，未因手机单端反馈重发桌面。

源码af1a9ef1。首次面板上传503，确认仍旧21后相同包重试成功，Android发布revision34且UI保持原值；未重启服务，503原因未确认，不归因为移动网络或存储。41154786797完整通过两原IP端口/域名API、严格CDN下载、全部API资产、原签名/包名版本及长度哈希门禁并发布qinglian-android-v1.1.13-preview-v22。公开重下APK与本地签名构建逐字节相同，28,356,078字节，SHA256 `149e2ad7a7be6473ca6b4ddd06d3af7e0e44fbdb9c47de17945914f90e77b11b`。APK可从App更新或公开Release取得；用户需安装22后复测兼容及报告新的完整HY2原因码，不能保证解除运营商UDP限制。

下一Android至少23，Windows/Ubuntu下一版至少7，不覆写旧发布文件。

# 移动网络443兼容入口与桌面preview6（2026-10-30 UTC，已上线，手机现场待确认）

用户恢复GitHub SSH凭据后，41144725838检查成功：x-ui/exports/HY2均active，原配额未满，无OOM/重启/异常记录。用户给出Android C-TIMEOUT/H-TIMEOUT，均为建立TUN之前的链路验证超时；独立公网原直连仍成功，不能把此结果当作移动运营商现场可达或封锁定论。

新增域名443/WSS数据桥接：复用现有gaozy.tech/Cloudflare Full(strict)，只将原生协议二进制流转交同一独立worker的127.0.0.1端口，原TLS后端继续私有CA/主机名验证，外部改为公共TLS根；原账号认证、父节点/账号流量、访客64GiB、续租/撤销和告知后的域名历史由原worker继续执行。没有新worker、数据库节点、端口/防火墙/BBR参数修改或额度重置。Go race覆盖完整流、TLS拒绝、失效/告知/额度拒绝、并发上限、复制节点及原生凭据不变；详见server/CDN_TRANSPORT.md。

既有域名部署默认启用，配置cdnCompatibility:false可关闭。Android21的User-Agent自动选择WSS，现有APK的NodeConfig已支持WS，断开后选择兼容即可取新入口，显示VMESS/WS或所选协议；不需新签APK，Android仍code21。Windows/Ubuntu preview6系统代理明确申请该数据通道；TUN明确申请原直连，保留同服务器/物理路由限制，不能宣称移动网络TUN已恢复。HY2仍是原UDP，普通CDN不能修复UDP受限。

服务器部署41146024522（源码cf54e110）加密备份后成功，配置/节点/计数保留；原HTTPS面板/WSS SSH PTY及Windows更新API保持。回滚门禁用精确Android转换器、固定V2Fly/HY2真实经CDN -> 原worker -> 原私有CA测速接口传输，验证CDN WSS、原额度/访客停止、独立原HY2均成功；不是只测试API或把直连测速冒充VPN。测试访客按正常API停止，未宣称删除无SSH测试的数据库行。

Windows工作流41146667091、Ubuntu41146669968均完整成功并发布各自1.0.0-preview6，含新接口的真实通道/原计量，原生协议、GUI、隔离/保留前缀TUN、安装卸载，Windows打包助手重启升级。公开重下核对SHA256SUMS、包内app/runtime/helper与源码、manifest和版本通过。Windows面板发布41147133154成功，真实owner导入官方Release与严格CDN完整ZIP下载/资源验证通过；preview5可在关于页检测并升级6。

- Qinglian-1.0.0-preview6-windows-x64-setup.exe：113,684,114字节，SHA256 `00593857da959d07f235037aecd65b7a5924481662121163e40399677527e53c`。
- Qinglian-1.0.0-preview6-windows-x64-portable.zip：131,812,501字节，SHA256 `b96389f9f29582ca13bca140023cbc5f16ed6d017f432c25b295e4ee0d2e2d72`。
- Qinglian-1.0.0-preview6-amd64.deb：20,869,132字节，SHA256 `40ba7174fdb12d577ae5a93406efe3f9874b6a355c847275e8f2fcbde2c3c1f8`。

下一Windows/Ubuntu至少preview7，Android下一版至少22；不得覆写已发布资产。已请求用户用移动数据重连手机兼容，目前尚未收到现场结果，不能记录为用户网络已恢复。电脑此前仅推测失败，不记录为实测复现。

# 移动网络双通道超时调查（2026-10-30 UTC，未解决用户现场）

用户明确仅实测Android手机，移动数据下兼容/HY2均超时；在线设备和剩余流量仍正常。电脑端“应该也一样”为推测，不能记录为电脑复现。完整客户端错误码仍待回复。

域名API独立检查online/quota/profile均200、配额充足，旧共享配置仍VMess TCP58939。服务器SSH可握手且指纹与固定主机身份一致，但现有GitHub Secrets在41141376362/41141375941均被拒绝认证（AuthenticationException），未读取服务器状态、未修改服务/节点。已要求用户确认变更并更新QINGLIAN_SSH_PASSWORD/USER/PORT或说明密钥登录；不得绕过主机密钥校验或把旧聊天密码写入仓库/日志。

为避免SSH阻断全部诊断，新增public_channel_smoke.py与手动qinglian-public-channel-check.yml：从固定SHA256的公开Android21读取引导资产，经严格公开TLS/CDN创建随机临时访客，再使用精确Android NodeConfig和固定V2Fly/HY2核心，实际通过代理访问原服务器原专用CA测速端点。41141771588成功：VMess TCP22685可达且传输256KiB，HY2 UDP22330传输256KiB，访客64GiB及无域名历史有效，最后调用guest/stop。不是CDN测速，也不修改真实用户、节点或额度。无SSH时不能删除测试访客数据库行，已按正常App停止/租约回收处理；不要宣称完成数据库清理。

这些结果只证明独立公网当时两种数据通道工作，不证明中国移动出口可达，也不能仅据此定性运营商封锁。尚无服务器修复或新的线路发布。客户端probe发生在建立TUN之前，不能无证据把初连超时归因MTU或BBR。恢复管理访问并结合错误码后，再考虑443域名/WS备用数据入口；普通CDN不能直接代理HY2 UDP。Android仍21、Ubuntu preview5、Windows preview5。

# Windows preview5 热更新、托盘和图标（2026-10-30，已发布并接入面板）

用户追加要求两种热更新、后台常驻及使用V2Ray图标。Windows 1.0.0-preview5：关于页独立后台同步Windows发布配置（强调色、密度、纯文本公告、材质许可），60秒一次，可关闭，保持连接和输入；代码包只从原固定HTTPS/CDN API下载，严格TLS、大小/摘要/版本/资源和归档路径校验，禁止降级/任意URL/脚本。必须先断开VPN并确认重启。非提权one-file助手校验父进程文件身份、等待旧GUI退出，仅替换Qinglian.exe/_internal，保留卸载程序和用户数据，新版启动check-in前保留备份，失败尝试恢复。不是无重启代码执行；首次必须手动安装preview5。完整说明见server/WINDOWS_UPDATES.md与windows/README.md。

关闭窗口默认隐藏到托盘并保持连接，菜单打开/断开/退出，关于页可关闭常驻；无托盘时正常退出，明确退出和程序升级始终执行清理并完整结束。用户选择的2dust/v2rayN蓝色图标来自固定提交57f17d5939e88c8e643ab49b90869d637765e75a，ICO/许可证SHA256固定、GPL-3.0来源许可随包保留，assets/.gitattributes确保Windows不改写被固定校验的许可证。应用仍是轻连，不冒充v2rayN官方构建。

服务端工作流40991488208（源码210c21b2）备份后部署成功：Windows独立更新表/API和面板、原HTTPS/WSS SSH PTY、原节点配置/流量计数保留。App更新页的Windows区可发布UI，或输入本仓库已发布版本让服务器校验并导入完整ZIP，避免CDN单次上传大小限制。Android更新表/API不变，原IP严格白名单只增加两个固定Windows读取端点。Go race权限/同源/CAS/回滚/归档测试与Qt数据热更新、连接中禁止替换、忙碌锁回归通过。

最终Windows工作流40994039222（源码cc651379）完整成功：真实平台/DPAPI/代理守护、TLS取消与截止、五协议、生产CDN与三通道及同会话回退、Qt、源码/打包TUN、打包Qt -> 独立one-file助手 -> ZIP替换 -> 新Qt check-in及卸载程序保留、实际安装/卸载。早期失败门禁均未发布：许可证CRLF校验、首次更新目录缺失、冻结子进程环境/父进程路径字符串比较。最终使用PYINSTALLER_RESET_ENVIRONMENT重启独立程序及os.path.samefile比较父映像文件身份，兼容8.3短路径/长路径/目录联接；诊断仅固定阶段与异常类，不记原始路径、凭据或终端输出。文件锁部分替换回滚有逻辑测试，但无断电、强杀助手或任意目录ACL故障保证。

公开标签qinglian-windows-v1.0.0-preview5：setup 113,683,732字节，SHA256 `147ea700e4051aa43790c291ba11497e88e6e9d9cb2088babbfc8bf34618799d`；portable ZIP 131,812,015字节，SHA256 `05c279a17e28a1083102e9e2734b1b4c06e7b165cc73a871d9c3996142dbfb5e`。公开重下校验SHA256SUMS、包内app/updater/helper/fluent/测试/installer归一CRLF源码、原生资源manifest、GUI/助手PE x64与图标一致。面板发布工作流40994718157成功：真实owner登录、固定官方Release导入、严格CDN完整ZIP下载及摘要/资源检查；首次40994570181因脚本urllib导入作用域错误在发布前停止，已修复后成功。没有中国移动现场、真实ChatGPT登录、Windows11 Mica外观或用户全局TUN实机验收。

下一Windows至少preview6；Android仍21，Ubuntu仍preview5。不覆写旧发布资产。Windows当前版本解析仅支持1.0.0-previewN，改正式语义版本前须同时扩展服务端/客户端解析和验收。ZIP更新保留卸载程序但不重写Windows安装器登记版本；需同步安装列表可运行对应setup。

# Windows preview4 连接状态修复（2026-10-30，已发布）

用户截图在没有前台任务时持续提示“请先等待当前操作完成”。根因是10秒一次的online/quota后台统计复用了前台task/working锁，慢请求阻挡连接，下一次轮询又重复占用。preview4将统计改为独立signal和单条在途请求，不取得/释放前台锁，不覆盖连接提示，失败显示统计暂不可用且下轮可重试，退出不等待统计超时。

本地与真实Windows Qt回归覆盖停滞/失败统计下连接可启动、重复计时不重叠、统计完成不释放正在执行的账号任务、失败恢复、退出、主题/简约与TUN选项。工作流40990143802（源码7fb7a807）全部通过，含真实协议/公网三通道及回退、源码/打包TUN、安装/卸载；首次40989721035漏改installer.iss版本导致构建中止，未发布。公开重下preview4后归一CRLF核对app.py/test_gui.py/installer.iss与修复源码一致，SHA256SUMS通过。

标签qinglian-windows-v1.0.0-preview4：setup 104,794,670字节，SHA256 `d9abf8537ef129e0c6a5423bc973a3716e957f65a1eba01c7dda42adddfb4c48`；portable ZIP 122,898,348字节，SHA256 `7afd3f443efa7866a888f2207b3a61e6ca4038cab6250f81bf9c68acefd9039a`。用户已收到直链。Android21/Ubuntu preview5不变。

# Windows preview3 与面板 SSH（2026-10-29，已发布/部署）

Windows 1.0.0-preview3（源码79476bde）采用Windows 11 Fluent风格，保留原生标题栏/Snap、亮暗/简约与托盘；符合条件的Windows 11请求Mica，其他系统纯色。安装和免安装ZIP均包含可选Wintun/tun2socks全局TUN，启用需管理员授权，固定同服务器节点并保留服务器物理直达，IPv4/IPv6临时路由与本应用适配器清理。系统代理仍可使用。详见windows/README.md。

Windows工作流40966148461成功：源码和打包后真实Wintun IPv4/IPv6保留测试前缀转发、助手IPC/清理、GUI、原生协议、生产三通道、同会话回退、安装/卸载。公开重下核验包内源码、manifest、固定CDN、核心架构和SHA256SUMS。安装包104,793,414字节，SHA256 `52acd630cb5085b69dd09887d00d2ee44092cf4481a9c83ccfd7b3cfecf0aad5`；便携ZIP122,896,914字节，SHA256 `3b8c2a89f1737af456790c373c862c9966e85e68af2e91e71050f62f7d56a345`。标签qinglian-windows-v1.0.0-preview3；中间preview2保留，下一Windows至少preview4。Android仍code21，Ubuntu仍preview5。没有Windows 11材质实机、中国移动现场、真实ChatGPT登录、用户全局TUN/UAC或长期稳定性验收；CI未接管运行器默认路由。

面板SSH部署40967055013（源码ed4a0d41）成功，入口 https://gaozy.tech/xui/qinglian/ssh 。仅配置的面板管理员HTTPS会话可用，连接固定本机127.0.0.1:22，校验本机SSH主机公钥；用户输入SSH凭据，不保存密码或面板终端记录。真实公网HTTPS登录、本地终端资产、严格WSS认证、SSH PTY命令收发/窗口调整均通过；原配置、节点和流量计数保留。完整Go race、实际Chromium桌面/窄屏交互通过。详见server/SSH_TERMINAL.md。此前模板commonJs错误导致验证失败，自动回滚；现改为上游js模板并加入完整HTML/浏览器回归，不能将此前失败运行算成功。


部署后通道复检40968282020成功：原CA严格验证、VLESS TLS/Mux、Trojan TLS和两条独立HY2经App双通道均实际传输，访客64GiB合并计量且无域名历史，测试设备已清理。首次复检40968022238在TCP成功后遇到无定位断言失败；加入仅输出源码行号的安全诊断后再次完整检查通过，未修改生产通道参数，首次失败原因未确认，不能据此承诺HY2长时稳定或运营商现场可用。

# Windows 1.0.0-preview1（2026-10-29，已发布）

用户授权新增Windows版并要求考虑中国移动。新增windows/ Qt六页GUI、亮暗/简约/托盘、账号DPAPI存储、现有面板账号/节点/导出、1..2048MiB测速、ChatGPT显式代理/WebView2参数与HTTPS诊断。系统代理模式，不提供Windows TUN/按应用分流/断网保护。安装和便携版内置Windows V2Fly5.54.2/Hysteria2.13.0/Temurin17.0.20+8，固定URL+SHA256校验，独立Windows版本；不递增Android/Ubuntu，不修改服务器。

默认兼容，自动模式初次HY2链路/网关故障时尝试真实TCP，保留同一账号或访客64GiB会话，不回退直连、不隐藏实际通道、权限/证书错误不当成UDP故障。控制API沿用固定gaozy.tech公网CA/CDN和原IP专用CA443/11452；已可能发送的POST不重放。普通CDN不承载HY2数据；没有中国移动Windows现场验收，不能保证全地区/时段可连。

Windows专属验证发现并修复：默认构建JDK8/源码编码差异，显式JDK17和UTF8；Winsock阻塞SSL文件读取不能靠另一线程shutdown及时取消，Windows改用非阻塞TLS+50ms select及固定HTTPS CONNECT/1字节响应校验；V2Fly transport/internet/tls/config_windows.go 在未设置disableSystemRoot时忽略配置中的CA，Windows仅对含专用CA的TLS出站设置disableSystemRoot=true，继续allowInsecure=false和主机名检查，不导入系统信任、不trust-all。

工作流40902702390（源码689a4256）全部成功：13项Windows/回退/DPAPI/注册表/Job测试（打包前仅守护项跳过，打包后13项全部通过）、10项共享TLS/CDN测试、真实非阻塞TLS取消/截止/证书/慢CONNECT夹具、五协议及HY2高性能实际传输、Qt六页/同意门槛、生产CDN和兼容/HY2保守/HY2高性能各1MiB、模拟HY2验证超时后真实TCP传输1MiB且只创建一次访客会话/原64GiB计量、精确随机测试设备清理、PyInstaller无控制台GUI/管道守护、Inno安装和卸载。Ubuntu共享回归40901517107也成功。没有中国移动现场、真实ChatGPT账号登录、长时间运行或全应用代理验收。代理配置快照+独立EOF守护，其他程序已接管的代理不覆盖，注册表恢复失败也清理核心；窗口程序用Win32 ReadFile读取守护管道，不能依赖PyInstaller windowed的sys.stdin。生产原生日志丢弃，公开loopback夹具可单独输出已知假凭据的诊断。详见windows/README.md及verification/WINDOWS_CHECKS.md。

公开发布标签qinglian-windows-v1.0.0-preview1，安装包100,984,195字节/SHA256 1ff8c381f9ebb3fd90966579a2b6aefdd9575a5aaaec6d57411902980e44feea；便携ZIP118,443,879字节/SHA256 0366876a04f1f14c59826b2aabec6ecdc99f162ac83eb6f96f87123d71e85e26。公开重下SHA256SUMS两项成功；包内manifest/固定CDN/引导配置字段白名单、归一CRLF后Windows及共享源码、GUI/核心/JRE的PE x64架构核验通过。无Authenticode签名。下一Windows至少preview2；Android仍code21/Ubuntu仍preview5，不覆写已发布文件。

# Ubuntu preview5 同步 Android v21（2026-10-27，已发布）

本次仅Ubuntu：HY2首次真实代理验证读取预算12秒、总15秒（含HTTP CONNECT及远端TLS）；兼容3秒/总8秒，连接本地代理TCP仍3秒。watchdog在取消/到期时shutdown验证套接字，取消不报连接失败且不启用系统代理。固定阶段/HTTP/证书/超时错误码不含原始异常或凭据，CA/主机名/响应标记/1字节长度要求保留；不修改服务端HY2参数、账号/访客额度、原UI/ChatGPT/TUN安全边界。域名/CDN入口沿用preview4。

本地34项运行测试，包括真实TLS响应延迟3.4秒、延迟CONNECT冷启动成功/普通超时、阻塞读头/读体取消、总截止、错误CA/主机名拒绝、安全错误文本及取消后清理。工作流40534372144通过完整Ubuntu24.04安装/卸载、GTK、原生协议、隔离TUN和公网兼容/HY2保守/高性能各1MiB传输、访客计量及清理后发布preview5。首次工作流40533967252因原生测试夹具旧方法签名失败，已更新夹具并完整重跑。公开重下校验随附SHA256SUMS、Deb版本/架构和包内runtime/app源码一致；20,872,416字节，SHA256 371070d6c1152f66008565ae4aab1484330378c81ed4f7f7da3fc6bdd028903d，标签qinglian-ubuntu-v1.0.0-preview5。下一Ubuntu至少preview6，Android仍21。不代表已确认中国移动现场HY2恢复。

# 2026-10-24 Android21 HY2首连容错与安全诊断（已发布，手机HY2仍待验证）

用户最终更正：仅测试Android，兼容可连接，只有HY2加速失败；报错仅泛称“网络连接错误”。因此未部署/提交新的CDN数据通道，也未改可用TCP/服务端HY2参数。独立公网40087013898仍通过VLESS/Trojan及同凭据双HY2实传，不能替代中国移动验证。

只读UDP包头窗口40088065762已结束（100秒），仅统计长度/方向/数量，无pcap、无peer或负载内容日志。窗口有accountRange Rx67/Tx68、内核无错误，最多1个活动HY2 worker；用户明确跳过配合试连，因此不能将这些包归因其手机，不能判定该手机UDP可达或被封锁。勿再次要求其保持加速反复测试。

已修复客户端容错缺口：新建HY2核心的链路验证读取等待由3秒改12秒，总验证15秒有界，单独watchdog检查取消/截止；正常TCP及运行中健康检查仍原3秒读取/8秒总预算。未跳过真实1字节代理验证，未自动重建访客会话/额度。连接失败按profile/core/verify/network/vpn/relay阶段给安全错误码；原生日志只在内存提取固定TLS/认证/UDP/超时类别，不显示、保存或上传原文。取消不再误报连接失败。

Android1.1.12-preview/code21，111测试通过，lint0错误/41警告、原签名保持；实际延迟HTTP夹具3.6秒可通过HY2首次预算，而普通预算3秒超时；已进入读头阻塞后取消约0.1秒通过，均不是实体手机测试。面板revision33；40089775248通过CDN下载、全部5个API资产、两IP端口、原CA/签名/版本和长度哈希并发布。公开重下核验28,353,926字节，SHA256 b121bf3538b2ef93d6174e5cf5c8653b7b87ca6fd38c30ac9094fa483c40f66b，标签qinglian-android-v1.1.12-preview-v21。下一Android至少22。Ubuntu仍preview4，未因手机单端问题重发。

此更新改善慢握手容错及可诊断性，不代表已确认移动HY2恢复，不能宣称解除运营商UDP限制。兼容通道是用户已确认可用路径。若之后仍失败，应依据新安全错误码继续，不凭未知来源UDP窗口或仅ping结果盲调服务器。

# 2026-10-24 gaozy.tech已上线，Android20 / Ubuntu preview4已交付

用户配置Cloudflare Token后，域名部署40084429142成功：公开源站证书、Full(strict)、域名后台真实登录、App API鉴权、原IP API白名单、原节点配置/计数及certbot.timer自动续期均通过。后台入口 https://gaozy.tech/ 不需旧端口。原IP API与HY2参数/节点保持，Cloudflare不代理HY2 UDP。HTTP根访问原先521，边缘HTTPS跳转40085980537已配置并验证，未再次重启VPN服务。Token只在GitHub Secret和服务器root私有续期INI，不进仓库/App/公开日志。证书与hook路径、回滚见server/DOMAIN_DEPLOY.md。

最终Android 1.1.11-preview/versionCode20，原签名，108单测、lint0错误/41警告通过。完整profile/quota/online/telemetry/updates五个API构建资产均含固定CDN入口，公开APK验收门禁逐一检查，防止在线心跳漏迁。中间v19已由v20替代，不覆写v19签名产物。面板revision32；40085769462通过CDN实际APK下载、全部API资产、两IP端口manifest/权限、原CA/原签名/包名版本及长度哈希验收并发布标签qinglian-android-v1.1.11-preview-v20。公开重下验证：28,352,238字节，SHA256 394aa314fd19108f45392b30c28f22fe0d6ceb43dace2f0c3dab4f81294c3fb9。下一Android至少21。

Ubuntu 1.0.0-preview4，工作流40085028187通过31逻辑测试、GUI/原生协议/隔离TUN、实际CDN控制API和三个通道各1MiB实传/访客计量/清理，并发布标签qinglian-ubuntu-v1.0.0-preview4。公开deb 20,868,388字节，SHA256 3211ce9d547f033e930a5a35f3e178bcebbd985f4f86f3da40e67f978013d239；重下核对manifest、runtime/app源码、CDN配置键与原CA通过。下一Ubuntu至少preview5。

CDN使用平台公网CA，原IP仍用专用CA；所有凭据只发到构建固定入口，不跟随重定向。原服务器测速和Ubuntu TUN节点限制保持原IP，不把CDN吞吐当VPN速度。POST发送后不重放。服务器复检40085031068成功。已询问用户移动网络打开域名是否能显示登录页，尚未收到现场结果；不能将独立公网验收称为中国移动现场恢复，更不能宣称所有VPN数据端口可达。历史候选/未部署段落仅为过程记录。

# gaozy.tech CDN域名候选（Android19 / Ubuntu preview4，等待Cloudflare凭据部署）

用户确认只有移动网络，已将@解析至原服务器，提供域名gaozy.tech。DNS A/AAAA为Cloudflare边缘，NS为glen/holly.ns.cloudflare.com；明确Qinglian客户端UA的HTTPS探测为Cloudflare521。尚未部署域名源站，不得称已解决现场故障。

已准备原生SNI证书/域名Host双匹配的HTTPS面板和API；IP客户端仍为原API白名单。仅真实Cloudflare源网段可将CF-Connecting-IP归一化到RemoteAddr，移除其余转发头，保留测速/统计边界。原IP私有CA和域名公开证书独立；不关闭TLS。域名部署workflow仅手动触发，先校验QINGLIAN_CLOUDFLARE_TOKEN，再加密备份、Go race、certbot DNS-01公开证书/自动续期、严格HTTPS、原节点计数和公网面板登录/API检查；失败回滚原二进制/配置/Cloudflare模式。详细步骤见server/DOMAIN_DEPLOY.md。

候选Android 1.1.10-preview/code19，108单测通过、lint通过、原签名核验；候选Ubuntu 1.0.0-preview4，31运行测试通过，完整Ubuntu CI待跑。CDN使用系统公网CA，原IP继续使用专用CA；JSON和APK控制入口可用域名，测速始终走VPN到原IP，Ubuntu TUN仍限原服务器IP。POST发送后不重放。Robolectric UI测试以专用shadow禁止后台访问真实面板，普通JVM真实TLS/信任测试保持，不修改生产校验。

尚未发布候选19/preview4，现有公开版本仍18/preview3。已要求用户把仅gaozy.tech的Zone DNS Edit/Zone Read/Zone Settings Edit Token存入GitHub Secret QINGLIAN_CLOUDFLARE_TOKEN；不在对话、仓库或App放Token。普通CDN不能直接承载HY2 UDP，不能保证数据通道在移动线路均恢复。下一步先配置Token并部署域名，真实CDN验收成功后再发布双端。

实际域名工作流40082102033已在首个凭据检查停止：QINGLIAN_CLOUDFLARE_TOKEN为空，未执行安装/证书/DNS/SSL/服务修改。Ubuntu完整fixture/GUI/原生协议/隔离TUN工作流40082020427成功；加密备份40082020391成功。发布门禁已准备：Ubuntu生产资产必须包含已部署gaozy.tech；Android v19发布检查必须走已配置CDN下载、原签名/长度哈希和19版本匹配，未部署域名不能误发候选。新workflow通过仅push注册且deploy job仅workflow_dispatch执行（a027059a），实际发布脚本/门禁4c32c74d。

# 2026-10-24 发布后用户仍无法访问（等待网络对照/域名信息）

用户报告仍无法访问、VPN后台也打不开，前述Android18/Ubuntu preview3不能称为已解决其现场故障。08:52UTC只读40079747621确认x-ui/HY2/exports active，TCP443/11451/11452监听，本机配额200；40079749747重新实传检查成功。08:54UTC只读40079841768增加GitHub运行器匿名公网探测：API443=401、API11452=401（鉴权正常）、原面板HTTP11451=200。没有发现服务器停机，也不能据此断言中国移动封锁。

用户回复目前只有移动网络无法对比，且有可用域名；已继续询问具体域名、DNS托管平台及是否接入Cloudflare，尚待回答。若确认线路相关，控制API/后台可考虑域名+CDN，但现客户端只信原专用CA且固定同主机端口，不能只改DNS或将任意域名设为备用；需相应明确的域名信任/源站HTTPS及新版双端实现。普通CDN不能直接承载HY2 UDP，数据通道仍需合适中转或支持CDN的独立传输。未擅自部署CDN、第三方隧道或重启服务。

# 2026-10-24 双端移动网络 API 入口修复（Android18 / Ubuntu preview3均已发布）

用户确认服务器能ping通，要求修复Android和Ubuntu。故障证据是Ubuntu独立curl到11452的SSL握手超时，不能据此说IP整体不可达或已确认运营商封锁。增加同服务器TCP443 API入口，保留TCP11452；原HY2 UDP443不变。x-ui直接TLS监听，保留真实peer，两个入口共享原CA、主机名校验和API白名单，均不开放面板管理。新配置tls.httpsPort仅允许0/443；所有端口绑定成功后才启动，失败释放已绑定端口。部署先加密备份，本机或公网检查失败回滚原二进制和配置。生产40078130882已成功，两入口本机/公网严格TLS验证通过，原入站配置与计数保留。

Android 1.1.9-preview/versionCode18原签名，105项单测、lint0错误/41警告通过。API优先443，网络失败尝试11452并记住本次可用端口；原始HTTP权限/配额错误和证书验证失败不切换。POST只允许在TCP/TLS建立前失败时重试，可能发送后不重放，避免重复注册/导出。测速和APK下载使用已确认的入口，仍经原代理/严格CA/长度哈希与原签名验证。面板发布revision30；40078479664完成两端口API与APK下载/哈希/原签名/版本验收并发布GitHub标签qinglian-android-v1.1.9-preview-v18。公开APK已重新下载核验，28,351,794字节，SHA256 b2c61fdf2f155705da2b0dc0923f4f98918f37d9ddba22e98a43cc8e38120707。下一Android版本至少19。

Ubuntu 1.0.0-preview3相同固定端口策略，保留原桌面、ChatGPT和TUN边界。运行逻辑28项（包含真实urllib HTTPS、正确CA/IP成功及未知CA/错误主机名失败）本地通过。Python3.12 HTTPSHandler兼容性已修复，不引用不存在的_check_hostname属性。最终工作流40078759209成功：Ubuntu24.04安装/卸载、GUI、原生协议、隔离TUN及兼容/HY2保守/HY2高性能各1MiB真实公网传输/访客计量/清理通过。标签qinglian-ubuntu-v1.0.0-preview3，20,869,764字节，SHA256 bf66114fc61caeb3c05aa727ead88374110c13ad22b9d8f004a944d573f3055a；公开重下核对manifest哈希、Deb版本/架构、实际runtime源码与原CA通过。Ubuntu下一版至少preview4。

本修复针对节点获取前的控制API；未改VPN传输协议、用户账号/配额、原HY2参数或其他AstrBot/NapCat/remote-control服务。未取得中国移动用户现场重测，不声称所有端口/网络已恢复，也未部署CDN。详见verification/MOBILE_CONNECTIVITY_20261024.md。

# 2026-10-24 移动网络连接故障排查（Ubuntu API TLS握手超时）

照片确认Ubuntu GUI在获取节点前无法连接面板；中国移动网络独立curl报(28) SSL connection timeout，系统时间正常，尚待非移动Wi-Fi对照。只读40072035438/40072340528及公网40072215503确认服务active、配额未耗尽、API200、CA与App一致且未过期、VLESS/Trojan/双HY2实传成功；不能称用户已恢复，也不能确定运营商封锁。只读端口40074421151确认TCP443空闲、UDP443为HY2，TCP11452正常；18443为独立远控不可占用。未部署替代入口，不能用丢失原始peer地址的简单代理绕过测速来源边界。仅更新只读诊断和记录，未重启生产/改节点/清额度，未发新App。详见verification/MOBILE_CONNECTIVITY_20261024.md。远端其他会话新增的AstrBot/NapCat/remote-control已同步保留，不修改这些项目。

# 手机客户端远控 0.2（2026-10-24，服务器已部署）

用户最终明确：网页与 Ubuntu 客户端通过手机客户端控制，手机客户端支持 Shizuku 或 ADB 直接授权，控制端每次连接 TOTP，后台可生成 TOTP 密钥。新增独立 `qinglian/remote-control/android-agent`（包名 com.gzy.qinglian.remote、versionCode1、debug 测试签名），手机主动 HTTPS 长轮询中继，不再依赖常开外接 ADB 电脑。手机连接密钥与管理员令牌隔离，只有控制端新会话验证 TOTP；网络传输重连不会重放操作。

后台 `https://107.150.7.124:18443/` 已由专用 `qinglian-remote.service` 部署，记录：https://github.com/gaozhenyang56-blip/redmi-game-toolbox-port/actions/runs/40062228900 。原 SSH Secrets / 固定主机密钥复用；服务/目录/证书独立，无原 VPN、x-ui、节点/数据库修改。外网严格CA/IP校验通过页面200、匿名控制401。使用独立自签证书，需要信任交付CA；不能关闭证书校验。根私有配置 `/etc/qinglian-remote`，TOTP绑定状态 `/var/lib/qinglian-remote`，版本化代码 `/opt/qinglian-remote/releases`。新服务不纳入旧备份脚本，后续升级/整机备份需单独覆盖私有配置和绑定状态。

后台初次以管理员令牌生成密钥及otpauth URI，验证码确认才生效；更换需旧码并确认新码，旧会话撤销。初始化令牌/手机密钥仅存在服务器root私有配置及会话私有交付文件，公开Actions仅有RSA/AES-GCM密文。不要提交实际密钥。当前尚未代用户绑定真实验证器。当前APK内置专用CA，Ubuntu .deb使用精确证书/主机名/错误类型限定的专用信任；浏览器仍需导入CA。

验证：12项Python/HTTP测试、浏览器实际生成/确认绑定/退出/新页重验/桌面手机布局与零JS异常通过；Android assembleDebug/lintDebug通过（0错误/10警告，含ADB入口内部API兼容性警告），APK签名结构验证通过。**没有真机授权/息屏采集/24小时运行或Ubuntu GTK显示验收**，不得称为这些通过。ADB直接授权App进程重建/重启后可能需重跑授权脚本；Shizuku同样需保持服务有效。截图约1FPS、不绕过密码锁屏。

# 手机远控独立原型（2026-10-24，未部署）

用户新增需求：Ubuntu 客户端或网页通过 ADB 全天候控制手机，检测亮/息屏、唤醒/解锁，每次连接需要 TOTP。新增 `remote-control/`，不改原 VPN、x-ui、Android versionCode/签名或现有服务。默认按常开 USB ADB 主机实现，用户尚未确认最终接入拓扑。

- Python 标准库本机代理、中文网页截图/触控、Ubuntu GTK3/WebKit2 临时窗口；独立访问令牌 + 每次连接 TOTP、私有文件重放保护、失败限速、内存会话。只解除无密码锁屏，不绕过 PIN/密码/图案。截图约1FPS，尚无息屏保持视频能力。
- SSH 隧道辅助复用原 SSH 主机/用户/端口及固定主机指纹；不读取 Actions Secrets、不部署生产。systemd 用户服务及安装步骤见 `remote-control/README.md`。
- 8 项 Python/HTTP 测试、Python/JS/shell 语法检查通过。未接入手机、未做 Ubuntu GTK 显示及 24 小时验收、未连接服务器；不能称为已上线或真机可用。

# v17 手机版连接优化（2026-10-20，已发布）

用户最终确认：只有多条HY2隧道放实验室；TCP协议对照、复用保活、自动选择直接作为正式功能。Android 1.1.8-preview/versionCode17，原签名；Ubuntu preview2不重新发布。已完成103项Android测试、lint0错误/41警告、Go race及真实V2Ray/TLS/Mux/双HY2分流计量检查；服务端加密备份/升级39502475591通过，配置/入站/计数保留；公网39503352519通过VLESS/Trojan TLS、VLESS Mux及双HY2两标签实际传输，合计2.5MiB、同一访客64GiB/无域名记录，仅清理随机测试设备。面板revision27已发布v17，发布下载核验39503677955通过原CA/哈希/原签名/版本；GitHub独立标签`qinglian-android-v1.1.8-preview-v17`，28,351,422字节，SHA256 `ae0a9c9e6730cfbfb79290af9646234776b6d3dcb18e2c04fb35e14d3dc2d4fe`。下一版至少18。

- 实验室“双HY2隧道”默认关闭，最多两个独立原生HY2客户端/本机SOCKS端口，固定同一远端及凭据。V2Ray按连接随机分配，敏感域名/UDP443与大陆/私网/DNS规则保留；统计汇总proxy、hy2-lane-1和compatibility。共享原账号/访客额度，不创建第二个访客会话；不是单连接带宽叠加，不保证提升。原aggressive及32/64MiB窗口不改，代价是更多资源/耗电/竞争。
- 正式TCP协议：面板默认、VLESS TLS、Trojan TLS。profile增加tcpProtocol可选空/vless/trojan，严格验证并回显；创建原主节点类型的独立worker，仍受原面板父节点启用/配额/到期和总资源上限约束，不扣周导出额度。旧App默认行为及凭据保留。当前固定V2Fly不支持REALITY，不展示伪入口。
- 正式TCP复用开关默认关闭，仅VMess/VLESS，最多4并发；Trojan不加Mux。TCP增加60秒空闲/20秒探测保活，保留原HY2 10秒/30秒设置。所有启动参数固化到Selection，续租和自动恢复不读取待重连偏好。
- 正式自动选择开关默认关闭：启动TCP/HY2各最多256KiB服务器链路探测，严格原CA/认证/响应标记/长度，不回退直连；差异不足20%保留手动偏好。连接成功前1字节真实验证。空闲每45秒探测，连续3次链路失败才切换；3分钟冷却、每10分钟最多2次；本地恢复预算耗尽也尝试备用通道。运行中切换可能中断下载；失败尽量回到原Selection/配置，不能假称无缝。401/403/429不作为线路失败。恢复/切换不重置GuestClient会话、用量及连接开始时间。
- 自动模式即使当前选TCP也保留同一高性能请求选项，避免续租隐式退休备用HY2 worker；ProfileMonitor锁与owner检查保留，旧请求不能覆盖新选择。网络切换重建原通道核心，重试预算保留。没有新增实体手机测速/跨网/安装覆盖验收，UI/服务测试不能冒充实机。

# Ubuntu GUI 1.0.0-preview2（2026-10-20，桌面界面更新）

用户要求手机版风格、桌面适配和简约模式，最新明确类似FlClash。Ubuntu独立preview2：宽屏左侧栏/双栏卡片（窗口1040px、内容800px断点），窄屏底部导航/单栏；六页面，Material3绿/紫亮暗配色，Cairo图标、原生单选语义的动画玻璃滑块。简约模式按用户澄清采用第一版普通桌面标签页/下拉框/单栏表单，保留全部功能并持久化；运行中切换不重建runtime、不改变连接选择/计时/账号草稿。

`ubuntu/ui.py`实现本应用stack的实时小图高斯模糊，排除玻璃自身/外部窗口，不使用屏幕捕获；约12Hz、像素hash复用、隐藏/最小化停止。新增Deb依赖python3-gi-cairo/python3-cairo/python3-pil；不得通过只改透明色冒充实时模糊。连接/runtime.py、tun.py、原生核心/服务端/Android均未修改。23项runtime和实际GTK生命周期/双布局/滚动像素回归及Ubuntu24.04工作流状态见verification/UBUNTU_CHECKS.md。已完成Ubuntu24.04工作流39444861380（源码b9d5947c）：23项runtime、GUI、六配置原生传输、隔离TUN及安装卸载全部通过并发布。公开deb 20,861,864字节，SHA256 `dbac16105776f1f7b29eaed42283ebe590d7e7522653da5277ab736e9eb5a07e`；标签`qinglian-ubuntu-v1.0.0-preview2`。已从公开Release重下校验，源码/API资产/root所有权/新增依赖及无签名管理员文件均核对通过。

# Ubuntu GUI 1.0.0-preview1（2026-10-19，独立桌面版本）

已完成Ubuntu24.04工作流39331825014（23项逻辑检查、GUI/原生协议/TUN/安装卸载）与公网39330914391（三通道各1MiB/实际计量）。最终Actions发布deb为20,845,464字节，SHA256 `6899b58d56ff50b0159a57219c4fda425cc5483c58e0179c355b1c2092b69260`，发布标签`qinglian-ubuntu-v1.0.0-preview1`。

新增 `ubuntu/`，针对用户另一个仓库 `wayne-hyperos4:ubuntu-to-go`：Ubuntu 24.04 Noble amd64 GNOME，预装官方来源 .deb ChatGPT、启动命令 `chatgpt`，以及 Clash Verge。另一个 `ubuntu-v2ray-guard` 分支只有低占用守护脚本，不提供 GUI。未修改这两个分支、原 Redmi 应用、现有服务器节点或 Android v16；Android 下一版仍至少17。

- 原生 GTK 3 完整桌面界面：连接、ChatGPT 优化、测速、账号/节点导出、关于，亮/暗/跟随系统。独立 Debian 包，桌面菜单启动，普通用户运行，TUN 通过固定用途 polkit 助手单独授权。
- 面板继续统一选择节点，无手工订阅/API配置入口。复用原 NodeConfig.java 编译 Java17 转换器；固定 V2Ray5.54.2、HY2.13.0、tun2socks2.6.0 与数据文件，下载校验 SHA256，证书和主机名严格验证。账号/访客 profile、15秒租约、64GiB访客、累计流量和256GiB周导出/7天节点均复用原合同；周导出 remainingBytes 不可当成主连接剩余而停VPN。
- HY2 默认高性能，保留保守可选；每次连接固定 options，仅服务器双重确认 labHy2/aggressive-v1 才使用同一 v16 窗口与BBR，未继续加大参数。敏感域名和内层UDP443经兼容通道。
- ChatGPT 专用启动加入 HTTP 代理参数、大小写HTTP/SOCKS环境变量、禁用QUIC；要求先完全退出旧实例，不能强杀用户进程。localhost/127.0.0.1/::1仍直连以保留本机 OAuth 回调。不关闭沙箱/TLS，不清用户资料。
- 系统代理支持规则（中国/私网绕过）与全局；TUN仅全局，IPv4/IPv6/DNS接管忽略系统代理的软件；TUN时也临时设置GNOME代理，避免遗留Clash本机端口。ROOT助手只读root-owned固定API主机，节点地址必须与API服务器相同；固定qltun0、表22042、优先级11090/11091，不执行用户配置/脚本；拒绝占用与已有TUN。不写原默认路由/resolv.conf；resolved只改自建链路，断开恢复。
- GUI关闭或崩溃时，独立代理守护恢复仅仍属于本程序的设置；root助手读到stdin EOF清理，核心通过Linux parent-death signal退出（独立Python wrapper，避免GTK多线程preexec_fn死锁）。被SIGKILL的root助手/机器异常不是保证清理的场景，文档保留重启/管理员清理办法。
- 连接成功前须经本地代理请求服务器1字节测速，严格CA/标记/长度确认，不能只启动核心即声称远端已连。测速1..2048MiB单路分段，180秒预算，明确为服务器链路，不回退直连；停止最多等当前10秒读超时。
- 账号登录/注册永久域名记录须显式告知；Ubuntu不读IMEI/Android ID/硬盘号，使用machine-id+UID的应用范围SHA256并由原服务器签发会话，不上传原machine-id，正常删除App配置/重装不重置绑定。无有效系统ID时才回退持久随机标识，不是不可伪造硬件绑定。会话/运行配置0700目录/0600文件；导出ZIP强制0600，失败保留幂等申请；过期token也能本机退出并说明服务器撤销是否确认。
- 完整构建、依赖、限制见ubuntu/README.md，验收记录见verification/UBUNTU_CHECKS.md。桌面包不能上传原APK更新接口；Android签名、面板revision24均不变。

# v16 HY2高性能转为默认功能（2026-10-18，已发布）

版本1.1.7-preview/versionCode16，原签名，下一版至少17；面板revision24。用户反馈现有激进参数提速明显且稳定性未变，要求正式实装。沿用原参数，未追加更激进的调优。

- 连接页新增“HY2 配置”高性能/保守玻璃滑块。加速通道默认高性能，无需实验室开关；兼容/加速通道的原有选择保持，不强制切换为HY2。旧labs.hy2实验键不再参与正式默认值，新transport.hy2Conservative缺省false，明确选择保守后会持续保存。
- 实验室仅保留四路并行测速、原始速度曲线，仍默认关闭。HY2客户端/server继续使用aggressive与原8/32MiB流窗口、16/64MiB连接窗口、原MTU/保活/TLS/敏感服务兼容规则。客户端必须同时确认服务器响应及节点aggressive-v1标记，不能仅本地改参数冒充双方高性能。服务端私有字段labHy2保留兼容，复用原按设备隔离节点；不改共享节点或其他设备。
- 手动连接时固化通道和性能Selection；运行中修改界面仅保存下次连接配置。续租解析/请求均使用同一不可变选择，自动恢复不变。profile请求专用锁串行化、切换Service所属Selection后丢弃旧返回；不在UI线程持有网络锁。访客也传入固化options，防止旧的false请求提前关闭正在运行的高性能节点。
- App将服务器旧标签“性能实验”显示为高性能/保守。原签名、账号/访客限额、默认服务器测速源和CF可选继续保留。仅App升级，无须改服务器代码、重启服务或再次下载1GiB重复测未变参数；既有原生/公网基线见v15记录。
- 92项Android测试通过，lint0错误/39警告；新增升级默认、保守持久化、兼容通道不请求高性能、服务器双重确认、双向待重连切换/恢复续租及正式页面入口回归。原HY2二进制摘要与32/64MiB参数断言保持。无新增实体手机安装或跨网络稳定性验收。
- APK 28,347,618字节，SHA256 `6b419316e6afc8f67a516808f0350319435fefb262a81c28b76fa26512c7c84c`；线上原签名/版本/哈希校验39171117919通过。源码和交接已推送，详细记录见verification/ROUTING_CHECKS.md。

# v15 大容量测速与来源隔离（2026-10-18，已发布）

版本1.1.6-preview/versionCode15，原签名，下一版至少16；面板revision23。用户澄清：大约800MB后只有测速失败且重试立即失败，其他上网正常；激进HY2实际GitHub下载约25MB/s，因此保留v14全部激进参数，不以降低性能修测速。

- 测速默认改为“服务器链路”，通过当前核心HTTP代理访问本服务器专用HTTPS流式测速接口，测手机↔VPN服务器，不依赖外部Cloudflare下载站点。Cloudflare外网测速仍可手动选择，来源及单路/四路合计明确标记；两者测量范围不同，不能把服务器源结果称为外网单文件速度。
- 使用原专用CA与主机名校验、已登录设备会话或当前访客凭据；接口只允许原始TCP peer为本机/本服务器地址，拒绝直接手机请求和伪造X-Forwarded-For。测速仍通过已计量VPN流量，原总配额和访客64GiB保持。每请求1..32MiB，流式32KiB缓冲、无HTTP压缩，4路/账号与8路/服务并发上限，断开即停止写出。
- 失败提示区分来源、HTTP码、超时与已接收MB，明确不代表VPN断开；读超时由4秒改10秒。停止测速把连接关闭移出UI线程，防止阻塞式disconnect卡住停止/重测；代际隔离和不回退直连保留。四路结果注明合计，总大小不乘4。
- 只读诊断39168800092：账号服务无重启、OOM及memory.max事件，峰值151588864字节，配额约5GB/1TB，不能把故障归因为服务端OOM或800MB限额。公网小容量五协议39168862614也通过；未复现手机Cloudflare原始失败码，不能宣称已证明站点封禁/限流原因。GitHub相关域名仍有兼容分流，25MB/s不能全部归因HY2；四路600Mbps也不能与旧单路速度直接作参数AB比较。
- Go race/86项Android测试通过（lint0错误/39警告）；面板先备份再升级39169479228。公网检查39169753935使用真实原生HY2 aggressive，四路32次×32MiB合计1GiB传输，超过800MiB后再请求立即成功，并验证账号实际计量、五协议/访客测速权限、原限额和设备隔离。仅清理随机测试账号，不修改真实用户节点或HY2窗口/BBR。
- APK 28,347,610字节，SHA256 `22c84395bcb9e2aa3698e934fb0adcf866aa0c9f6193c6d8d5e884273137af09`；原签名/线上下载检查39169962893通过。无实体手机重现/覆盖安装或同网络前后速度验收，需用户用默认服务器源复测。详细记录见verification/ROUTING_CHECKS.md。

# v14 速度实验室（2026-10-18，已发布）

版本1.1.5-preview/versionCode14，原签名，下一版至少15；面板revision20。关于页新增独立“速度实验室”，三个项目均默认关闭，用户明确要求集中于速度。

- HY2激进性能：断开VPN后明确开启，仅加速通道请求labHy2；必须收到服务器确认才连接，不默默退回保守实验。每设备独立实验HY2凭据/端口，普通节点和同账号其他设备保持不变；访客也可使用，仍合计原单次64GiB。关闭并重连恢复普通节点，并停止本设备旧实验worker；断线恢复续用同一实验节点和原配额。
- 双方使用官方HY2.13.0支持的最高激进BBR档aggressive；窗口初始单流8MiB/连接16MiB，上限单流32MiB/连接64MiB。服务器ignoreClientBandwidth=true，无固定Mbps限制，保留MTU保守配置、证书/主机名验证及敏感服务经兼容的规则。不是把整数设置到无限大，也不承诺理论1Gbps；线路不佳可能更慢、波动/耗电/内存更高。服务器系统参数、原共享服务及普通/导出节点默认不改；物理带宽和服务总资源仍共享，不能保证无竞争。
- 四路并行测速：可选4路固定请求并发，按所选总大小分摊，严格限制合计接收字节，不下载四倍；只影响App测速，不改变其他软件的下载方式。停止会关闭所有活动请求并隔离旧回调，代理失败不回退直连。
- 原始曲线：可选约250ms采样，默认仍近1秒窗口；全程平均算法不因图表模式改变。单/四路平均都包含起始连接与分段等待；四路结果注明模式，测速页显示当前设置。只是观察工具，不虚构速度提升。
- 83项Android测试、lint0错误、Go race、原生五协议及激进HY2传输通过；线上同账号设备隔离、参数读取、恢复普通、访客实验限额/无域名记录通过。面板升级39145013500，引擎部署39145319338，APK原签名下载核验39168272789。详见verification/ROUTING_CHECKS.md。无实体手机测速对比或安装覆盖验收。

# v13 可选分流、独立账号页与访客连接（2026-10-18）

版本1.1.4-preview/versionCode13，沿用原签名，下一版至少14。面板revision17已发布。下文旧版本描述冲突时，以本节为准。

- 账号入口改为独立AccountActivity，不再用长弹窗；登录/账号概览/导出分组，Material输入框、顶部返回。无需登录也可连接：每次手动连接64GiB（界面简写64GB），兼容与HY2合计，自动恢复/续租不重置；手动断开后再次连接创建新会话。访客使用Android ID摘要和随机256位会话凭据，不占一设备注册名额，也不记录域名。仍受原节点总配额/到期与全局资源上限限制。账号永久域名记录仍须明确同意。
- 应用黑白名单新增独立开关，默认关闭且保存旧名单。规则模式且关闭应用分流时，私网/大陆域名和IP直连，其余代理；开启后沿用原应用黑白名单行为；全局模式全部代理。固定版本geoip/geosite数据库随包，安装时校验摘要，国内DNS与代理DNS分开；保留HY2敏感服务经兼容通道的规则。变更需重连。
- 毛玻璃找到真实滚动采样错误：手动绘制ScrollView时必须扣除scrollX/scrollY，否则截取空白。修正采样坐标，统一小图CPU模糊；显示位图为不可变副本，避免复用缓冲导致旧帧。默认透明度92%、半径16dp、前台20Hz，像素未变不重复模糊，隐藏/后台停止；原个人外观设置保留。真实ScrollView滚动测试覆盖颜色变化、旧位图不被修改；仍无用户手机GPU/观感验收。
- 原面板分为概览、账号、节点、域名记录、App更新、在线设备六个真实URL页面；账号/节点支持搜索与分页，移动端布局适配。保持原登录与同源校验；Axios沿用原baseURL相对路径，避免自定义面板前缀重复。
- 用户确认Wi-Fi下兼容通道同样波动。只读诊断未发现服务重启、UDP缓冲错误或明显资源压力，但不能定位用户链路根因。App与账号HY2工作进程使用官方BBR conservative配置，未设置任意固定带宽；测速图按近1秒窗口显示，全程平均仍含分段等待。此调整不等于已解决手机速度波动。
- 78项Android测试通过，lint0错误/37警告，原签名验证通过。Go race、实际V2Ray大陆/私网/全局路由、五协议真实传输及公网访客合计64GiB限制/新手动会话重置/无域名记录检查通过。部署前加密备份，原节点保留。详细工作流、APK摘要与验收边界见verification/ROUTING_CHECKS.md。

# v12 账号独立连接、导出与界面更新（已发布，2026-10-18）

开发版本1.1.3-preview/versionCode12，原签名；下一版至少13。已原签名发布面板revision14；71项Android测试、Go race、公网五协议与App实际配置验证通过，线上APK哈希/签名/版本检查39140123933成功。完整记录见verification/ROUTING_CHECKS.md。

- 登录/注册支持自定义用户名密码、同账号多设备、同Android ID摘要限注册一次。主连接使用账号独立凭据，兼容协议仍由原面板选择，加速受原开关管理；主流量累计到账号及原面板入站，不占每周导出额度。
- 五协议独立导出，每周256GiB预留，7天到期；备注用于App、面板、URI、ZIP名，幂等重试校验协议/大小/备注。原节点与旧App保留。
- App显示账号累计流量，面板显示全部账号总计/明细。注册或登录前必须明确同意永久保存主连接及导出连接域名/时间；不含HTTPS路径/查询/内容，不做TLS解密。历史归属校验，永久不自动删除；后台资源请求也记录，域名不一定完整，不得声称浏览器页面历史。详见server/ACCOUNT_API.md。
- 毛玻璃默认透明度88%、半径32dp，前台约30Hz帧回调持续采样，未变不上传，后台/隐藏注销。外观中可调透明度20..100%、半径16..48及持续刷新开关；旧Android仍真实CPU模糊。增加连接成功650ms光环/缩放动画。
- 下载测速可选1..2048MiB，分段最多32MiB、最长3分钟，未达所选大小明确标记。HY2增加禁用路径MTU发现、10秒保活和30秒空闲设置；服务器诊断无重启/UDP丢包，运行器三次279..292Mbps，只能说明该路径短测，未证实手机20..150Mbps波动原因，不能承诺已修复。
- 新服务qinglian-exports监督独立原生worker，管理/auth只loopback11456，端口22000..23999。含主连接每用户8条、总16条、768MiB上限。主连接180秒租约、15秒续租；流量/历史错误关闭。原Xray记录FIFO需保持读写keeper防初始化关闭导致EOF，真实集成测试覆盖此坑。
- 本地Android测试、Go race及五协议真实传输/域名/限额/主配额测试见最新verification记录；无实体手机安装覆盖、GPU观感或到手机测速验证。

# 实时毛玻璃与页面切换动画（versionCode11，2026-10-18）

当前1.1.2-preview/versionCode11，下一版至少12，沿用原签名。用户要求更强、实时的毛玻璃，并为页面切换增加动画。

- FrostedBar从滚动/布局事件后40ms截取，改为前台ViewTreeObserver pre-draw取样，子控件文本/图表/页面动画变化也随画面更新。两块1/8尺寸条带位图交替复用，像素相同不更新ImageView，防止自己的invalidate造成永久重绘循环；没有后台/静止定时器。
- 模糊半径由18dp提高至28dp，四边增加36dp采样余量，减少边缘拉伸；减薄遮色，提高背景透光。API31+继续GPU RenderEffect，API26..30在小图上做三遍可复用数组的双向盒式模糊，是真正模糊而非仅半透明。文字、图标在独立上层保持锐利，导航玻璃选中块也降低遮盖。
- active、attach、窗口/自身可见性控制pre-draw监听，pause/隐藏/detach移除监听并释放位图，resume/重新显示恢复。采样仅ScrollView，不包括浮栏，布局/系统insets规则不变。没有屏幕录制或全屏截图。
- 四页切换使用内容区域先淡出后淡入（各100ms），叠加6dp/220ms的轻微位移；导航栏固定。快速切换终止旧transition/位移，页面保存重建和pause也清理；遵从系统动画关闭设置，不重启VPN或测速线程。
- 新回归验证无滚动的内容变化刷新、相同像素复用、隐藏/恢复/移除、API30真实边缘模糊及快速切页/生命周期/导航位置。自动渲染不能代替手机GPU观感和实际帧率验收；签名、构建与面板发布见verification/ROUTING_CHECKS.md最新节。

# HY2服务兼容与可选应用预设（versionCode10，2026-10-18）

当前1.1.1-preview/versionCode10，下一版至少11，沿用原签名。下方为历史记录，冲突以本节为准。

- 用户确认ChatGPT App中的Codex Cloud及Google/GitHub头像在兼容通道全部恢复。公网同一运行器的双通道TCP检查中头像均200；ChatGPT匿名请求两边均403，不能推定已登录App的行为。真实本地HY2和V2Ray串联UDP64/1200/1350字节通过。未复现手机问题，根因尚未证实，不能宣称确定是HTTP/3或IP封禁。
- App HY2配置增加由同一已认证profile返回的兼容outbound。Google头像、GitHub、ChatGPT/OpenAI及相关资源域名经兼容；内层UDP443亦经兼容；其他保持HY2。外层HY2 QUIC不受内层规则影响。使用V2Fly实际支持的HTTP/TLS sniffing获取IP连接中的域名，会将目标重写为嗅探域名；未使用不支持的routeOnly。域名嗅探不可用（例如ECH）时不能保证识别，用户仍可切整个兼容通道。
- DNS规则优先，解析仍通过代理TCP DNS；无DIRECT出口。HY2配置revision合并兼容与加速两者revision，面板改变兼容节点也会提示重连。通知用量汇总proxy和compatibility两标签，服务器共用原配额逻辑不变。生产服务无需重启。
- 分流页新增可选“常用代理应用预设”：点开才将精确已知包名且已安装启用的应用预选，合并之前白名单，可逐个增删；保存切白名单、取消不写。保留独立黑名单与规则/全局选择，全局仍忽略名单，规则重连生效。名单是人工常见应用预设，不能自动判断任意应用的网络需求，不按显示名称模糊匹配。
- 新增真实核心混合路由测试：SOCKS连接原目标是IP，HTTP Host及严格验证证书的TLS SNI为头像/ChatGPT时经兼容成功；HY2端点故意不可用时普通Host失败，证明没有普遍兼容回退。手机TUN、登录后ChatGPT/Codex和头像恢复仍需安装重连复测。最终构建、原签名和发布检查见verification/ROUTING_CHECKS.md。

# 多协议与统一面板（versionCode9，2026-10-18）

当前1.1.0-preview/versionCode9，下一版至少10，必须保留原签名。用户明确授权App支持多协议、同一个现有x-ui面板统一管理，不建立第二套用户面板。

- 兼容通道：VMess/VLESS/Trojan/Shadowsocks，TCP原生/HTTP伪装与WS，可校验证书的TLS。VLESS encryption=none、无XTLS流控；VMess AEAD/alterId0；SS仅AES-GCM/ChaCha20 AEAD，不支持SS2022、Reality/XTLS/gRPC。Trojan必须TLS，不允许insecure。
- 加速通道：Hysteria2 v2.13.0官方固定摘要Android ARM64二进制，通过仅loopback SOCKS交给原核心统一DNS/统计/延迟/TUN转发。官方Android二进制最低Android29，App其它协议仍Android26+。保留根证书/主机名校验，进程日志丢弃，配置和CA放应用私有文件，停止删除，恢复沿用原预算。没有静默直连回退。
- 原x-ui“轻连 App”选择各协议现有入站，配置与计数保留；新增Hysteria2卡管理启停与绑定当前配额入站。App只有兼容/加速通道切换，具体节点参数仍由面板指定。非VMess节点需先安装v9；保持原VMess默认，不强制切换。
- Hysteria2服务由hy2_manager.py监督，管理/认证只监听127.0.0.1:11453，流量API只监听127.0.0.1:11454并验证独立令牌；管理HTTP需私有Bearer。公网仅UDP443。独立systemd单元，原服务不替换；原/etc/x-ui目录mode000，需要CAP_DAC_OVERRIDE访问，保留原目录权限；原API私有CA用于加速TLS，App仍验证主机名。
- 加速通道与绑定入站共用原SQLite流量/到期/启用状态；Hysteria TX=上传、RX=下载，累计计数取差，事务原子增加原计数，每秒检查。限额/到期/停用立即进入停止流程，数据库或记账异常关闭服务。新进程清空游标，不复用旧计数。未写入的最后采样窗口可能在进程崩溃时丢失，额度可有约一秒及缓冲的超量，不宣称严格零误差计费。
- hy2.json在/etc/x-ui/qinglian/中root0600，独立随机认证、管理、统计令牌，不改原API配置。unit为qinglian-hy2.service。加速访问私网/loopback/链路本地由ACL阻断。禁用可在面板保存；systemctl stop/disable该单元可单独回滚，不影响VMess。
- 已通过61项Android测试、10项Go race测试、6组真实V2Ray协议/传输矩阵、4项管理器测试及真实本地QUIC下载/记账/限额断开测试。面板升级39100328172及HY2部署39100713900成功；公网HY2 39100833176、兼容39100833192通过。APK已发布面板revision9。最终部署/公网与安装包详情见verification/ROUTING_CHECKS.md；无实体手机QUIC/TUN/安装覆盖验证。

# 服务器吞吐诊断与缓冲优化（2026-10-18，无App版本变更）

用户反馈不装BBR不到1MB/s、装后峰值约5MB/s，并确认同节点v2rayNG同速。不能将问题归因为轻连独有开销，手机运营商/网络类型尚未确认。

- 只读诊断run39098794750/39098852244：2vCPU、低负载、约1.6GiB可用内存，Linux6.8，BBR+fq实际生效。原tcp_rmem上限6MiB、tcp_wmem上限4MiB、core rmem/wmem上限212992。现有连接RTT167..229ms；一条流bytes_retrans102546/bytes_sent737426（约13.9%），这是累计字节重传比例，不能称为手机链路实时丢包率。后续未持续观察到大流，不能给出同一手机调整前后对比。
- 有限8MiB/路下载，服务器单路262Mbps、4路714Mbps；首次16MiB请求HTTPError，后续8MiB正常。是服务器出站下载，不能证明到手机的1Gbps下行。
- run39098913648已应用可回滚优化：仅core rmem_max/wmem_max和tcp rmem/wmem最后一个上限提高到33554432；最小与默认分配保留，不预分配32MiB/连接、不改BBR/fq/MTU、不重启服务或改节点。
- 持久配置/etc/sysctl.d/99-zz-qinglian-buffers.conf；原值备份/etc/x-ui/qinglian/network-tuning-backup.json，root0600。qinglian-network-tune.yml支持mode=rollback，恢复原值并移除自己的配置；状态与预期不符拒绝覆盖他人修改。写入/本机服务检查失败会立即恢复原值。
- 调整后服务器单路347Mbps/4路755Mbps，流量短、测试时刻不同，不能把差额归因于调参。原BBR/fq仍正常。实际App配置转换+官方固定核心的运行器VMess基线102.29Mbps，非手机结果。另一运行器复测56.33Mbps/204请求212ms，低于基线102.29Mbps/151ms；两次网络路径/时刻并未受控，因此没有证明实际提速，也不能仅凭这组短样本归因缓冲调整。
- App仍v8、原签名；无需新包，重连VPN再测同一网络/下载源。若仍慢，下一步采样运营商/高低峰/有线WiFi对比并选路由合适的节点；不能承诺单靠App跑满跨境1Gbps。

# 更新误报修复（versionCode8，2026-10-18）

当前1.0.7-preview/versionCode8，下一版至少9，原签名。

用户反馈在线/配额正常但更新不可用，并确认恢复默认界面场景。v7在UiTuning.reset后把当前revision加入rejected保护，UpdateMonitor.accept却将save拒绝误判成连接失败，且提前终止APK检查。v8保留这一保护，明确跳过被拒绝的UI，继续检查已验证的APK；新revision仍可应用。恢复失败界面的自动回退同样覆盖。网络/证书/HTTP/格式失败改用安全分类文案，不输出URL、令牌或原始异常。

生产更新接口和真实APK下载复查Actions39098407422成功，故此案例不是面板服务中断。最新构建与发布验证记录见verification/ROUTING_CHECKS.md。实体手机仍需安装新版确认。

# 导航对齐与面板更新（versionCode7，2026-10-18）

当前1.0.6-preview/versionCode7，下一版至少8，沿用原签名。下方为历史记录，冲突以本节为准。

- 底部导航采用显式绘制的图标+文字整体居中，避免系统复合drawable排版差异；保留RadioButton文字、点击、拖动与无障碍选中语义。默认图文间距由4dp缩小为2dp，按字体大小扩展高度。
- 原x-ui新增“App 热修复与版本发布”：独立SQLite保存递增版本及最近20次历史；支持发布/回滚界面参数、上传APK，最近3个APK保留。写操作仅面板登录用户且同源，App令牌无发布权限。
- 严格界面白名单：navHeight64..96dp、navIcon18..30dp、navText10..16sp、navGap0..10dp、glassMargin0..16dp、glassEnabled布尔。拒绝未知字段/脚本/任意URL。App前台30秒检查，配置原子保存、稳定启动确认、失败恢复上一版，关于页可恢复默认。刷新Activity不重启VPN。
- 完整APK仅从固定HTTPS API下载，保留CA/主机名校验与Bearer，不跟随重定向。最多64MiB，校验长度/SHA256、包名、更高版本号、最低系统兼容性、原签名证书后由系统确认安装；不静默安装。Android未知来源授权后需再次点安装。
- updates.json与既有私有API资产一致忽略，不提交令牌。首次手动安装v7，后续才能使用面板更新接口。
- 生产升级run39097892611成功：部署前加密一致性备份已下载并校验；原入站配置/计数、私有配置/TLS保持，原面板登录与发布/回滚、公开HTTPS及权限边界检查成功。旧二进制保留x-ui.qinglian-before-updates-<sha前12位>，异常自动回滚。
- Android55项测试、Go9项race测试、assembleRelease与lintRelease；原签名验证。实际下载发布验收及最终摘要见verification/ROUTING_CHECKS.md。没有实体手机布局、覆盖安装或安装器验收。

# 苹果风格毛玻璃与滑块（versionCode6）

用户要求加入接近苹果的玻璃效果。顶部Toolbar与底部悬浮胶囊导航现使用FrostedBar（圆角、柔和高光、细白边、轻阴影），文字/按钮不模糊，保留M3配色与亮暗切换。Android12/API31起，缩小至1/8的页面条带快照经GPU RenderEffect模糊；低版本使用半透明底色。

仅在滚动、布局或页面切换时更新，40ms合并请求，不做每帧全屏截图；后台释放快照并取消任务。截图只在内存内，仅绘制应用自己的ScrollView，不需屏幕录制权限，不改VPN/服务器。

用户追加要求所有并排切换使用苹果玻璃滑块：GlassSegments统一规则/全局、黑白名单和底部四导航；单个选中块180ms滑动，支持点击与横向拖动，取消不提交，RadioButton保留原生选中语义，标签层Z高于玻璃块以保证对比度。黑白名单独立存储、重连生效及外观切换逻辑保留。

根布局改为FrameLayout叠层，页面在工具栏/导航下滚动，内容上下预留对应栏高度；系统栏insets仍由根消费一次，保留v5底部留白修复。原签名，版本1.0.5-preview/versionCode6，下一版至少7。设备实际GPU观感和帧率未实机验证。

# 性能与稳定性更新（versionCode5）

用户实机反馈网页/视频/下载更慢、稳定性不足、测速延迟偏高，并上传截图要求去除底部留白。此次保留同节点/同核心，不改生产入站或服务器参数。

- 网络选择对齐v2rayNG1.9.46：requestNetwork请求单个最佳非VPN网络，增加普通CHANGE_NETWORK_STATE权限；处理能力更新和旧网络迟到onLost，停止后的回调无效。
- App UDP/TCP53路由至核心DNS outbound，内部DNS使用TCP经VMess到1.1.1.1/8.8.8.8，带核心缓存，UseIPv4优先避免未确认可用的IPv6出口等待；IPv6 TUN路由保留捕获，不引入IPv6直连。没有DNS DIRECT出口。
- 转发进程退出自动恢复，健康核心保留；核心停止则重启核心，保留TUN、分流、当前profile和累计用量。单个worker串行，去重、取消保护、连接代际校验，60秒最多3次、500/1000/2000ms退避，反复异常明确停止而非无限循环。
- 测速延迟改用CoreController.measureDelay，主/备用URL与v2rayNG1.9.46相同。核心内部两次请求复用连接取较小值；UI明确此算法。此前三次强制冷连接中位数与之不可直接比较。没有修改延迟数值，没有DIRECT回退。
- 底部由根布局处理系统栏insets并消费，阻止BottomNavigationView再次增加底部padding；系统导航按钮保留。覆盖非零insets及重复分发的布局回归。
- 真服务器探测run39079192014成功：使用Java直接编译App的NodeConfig生成真实配置，经过VMess完成HTTPS204和1MiB下载；App形式UDP DNS经SOCKS入口验证，冷/热/AAAA查询22.9/0.11/0.08ms，AAAA空响应正常。运行器HTTPS56ms不是用户手机延迟，不作为提升幅度。
- 版本1.0.4-preview/versionCode5，原签名不变。下一版至少6。手机侧实际性能、网络切换、进程恢复仍未通过实体设备复测，不能声称已与v2rayNG性能持平。

# 本轮交付状态（2026-10-17）

当前版本 `1.0.3-preview` / versionCode `4`，包名 `com.gzy.qinglian`，Android 8.0+ / ARM64。下方原交接仅作历史，冲突以本节为准。

- 标准 Material 3、亮色默认、亮色自适应图标；工具栏外观按钮支持浅色/深色/跟随系统并保存选择。
- Surfboard 风格应用黑/白名单，两份名单独立保存，支持搜索和多选。连接页提供规则/全局：黑名单所选直连，白名单仅所选走 VPN，全局忽略名单。修改后重连；白名单为空或仅含不可用应用时阻止连接。轻连自身绕过 TUN，避免核心循环。
- App 只有一个当前节点，不提供节点或 API 编辑入口。现有 x-ui 的“轻连 App”页提供“App订阅节点”，选择同账号下启用的单客户端 VMess TCP/HTTP、alterId0、无TLS入站；不支持的入站不允许选择。选择写入独立 preferences，不修改入站配置和计数。
- 选择按入站ID持久化，修改选中入站的 UUID/端口等会自动反映到 profile。App 每15秒刷新节点状态，每次连接重新获取；配置更新需重连，API获取失败不静默回退旧节点。API服务器地址/TLS根仍构建固定，迁移API主机需要更新App。
- 真实在线数量每5秒、配额每60秒更新；失败/过期不伪造零，total0不限量，expire为秒。设备心跳绑定VPN服务，每10秒、断开离线、generation/sequence隔离旧会话，30秒无心跳离线。安装ID随机，不收集IMEI/浏览内容；首次使用有上报说明。
- GitHub Actions SSH已成功。实查Ubuntu24.04 x86_64/glibc2.39、x-ui0.3.2/Xray1.4.2。部署前完整目录/原二进制/SQLite一致性数据库/服务单元已加密备份并下载校验，SQLite quick_check通过。服务器保留 `/usr/local/x-ui/x-ui.qinglian-previous` 回滚二进制。
- x-ui覆盖层已部署（Actions39048482539成功）。原面板登录/设备页、选择列表及同ID保存、原入站未改变、计数未重置、App令牌不能读管理员明细均已在线检查。App专用11452端口严格HTTPS，仅开放四个App路由；私有CA限此API使用，保留主机名验证。原面板HTTP地址保持原样。
- 最终APK含真实node/online/quota/telemetry/profile资产及API CA公开证书；不含root/面板密码、签名私钥或TLS私钥。私有资产和APK不提交公开Git。保留原签名，证书指纹见 verification/RELEASE_CERT_SHA256。历史v4基线；此轮已递增5。
- 验证详情和实际限制见 [verification/ROUTING_CHECKS.md](verification/ROUTING_CHECKS.md)。没有手机覆盖安装、Android实际TUN/黑白名单出网或两台真实手机验收；不能把Robolectric或Linux探测说成手机测试。

## 原交接历史（versionCode2）

# 轻连 VPN — Codex 交接报告

交接基线：2026-10-17，`1.0.1-preview` / versionCode `2`。本报告描述实际完成状态，不代表所有用户目标已完成。

## 1. 最终需求，按用户最新修正执行

1. Android 原生应用，用 V2Ray 连接；固定内置且只有一个 VMess 节点。节点为 TCP、HTTP 伪装、alterId=0、无 TLS。真实地址、UUID 已在原会话提供，不公开。
2. Material 3 Expressive / 动态配色 / 深浅色，漂亮图标；已使用双色连接环的原生自适应矢量图标，支持主题图标。
3. 延迟、下载测速。代理失败不能直接回退测本地网络；可取消下载，显示速度与用量。
4. 通知栏每秒显示当前上传/下载速度和本次上传/下载流量，可断开连接；App 关闭界面仍保持后台 VPN。
5. **在线数量与服务端剩余流量直接显示在连接页**。界面已做好，但真实数据未接入。在线数量按设备数统计，不代表去重自然人数。
6. 设备详情（名称/型号/系统等）要直接出现在用户**现有 x-ui 面板**。不要把独立后台作为最终方案。
7. **接口地址与只读客户端凭据固定内置 APK；App 不允许输入、编辑或切换接口。** 代码里 assets 配置仅是构建方式，不是 App 设置。
8. 用户**没有订阅链接**；不要再次要求订阅链接，需要服务器只读 API。
9. **保留原来的发布签名**，后续同签名覆盖升级。禁止另生成发布私钥。

## 2. 已完成的真实内容

| 模块 | 当前状态 |
|---|---|
| 原生 UI、图标 | 完成；连接/测速/关于三页，Robolectric API35 原生绘图与导航通过 |
| 固定 VMess 配置转换 | 完成，生成 v4 风格 V2Ray JSON；同版本 Linux V2Ray 5.54.2 配置校验通过 |
| Android VPN | VpnService + AndroidLibV2rayLite 5.54.2 + BadVPN tun2socks，前台通知、系统授权、停止清理、底层网络回调 |
| 测速 | 显式经 127.0.0.1:10809 HTTP 代理，无 DIRECT 回退；3 次 Google 204 请求取中位数；Cloudflare 下载最多约 32 MiB / 接收约12秒 |
| 通知栏流量 | 每秒查询 proxy outbound uplink/downlink 计数（读取后归零），累计本次用量，按实际间隔计算速度 |
| 连接页卡片 | 实时在线数量、服务端剩余流量并排显示；未知值显示待接入 |
| OnlineMonitor | 只读 Bearer GET，期望 {"online": 非负整数}，每5秒查询；地址未配置 |
| QuotaMonitor | 当前只解析 Subscription-Userinfo 头，total=0 表示不限量；每60秒刷新；地址未配置，需要按无订阅方案改造/对接 |
| 发布版 | ARM64，minSdk26 / targetSdk35，versionCode2，已签名并打包；原签名私有保留 |
| 自动检查 | 16 tests passed；lint 0 errors，剩余为非阻塞警告；APK ZIP/签名检查通过 |

**未进行实机 VPN 联网验证。** 原生 UI 绘图不是手机截图；本地 HTTP fixture 不是目标服务器测速。曾尝试目标节点联网探测，当前环境不能完成，不能声称服务器可用或故障。

## 3. 未完成与连接阻塞

- 尚未成功 SSH 登录；没有读过服务器数据库，也没有改过任何 x-ui 或系统配置。
- 用户确认 SSH 端口为 22，提供了 root 登录信息；面板端口为 11415。服务器 IP、密码及完整 VMess 不写入公开仓库。请用户通过安全途径给接手 Codex 重新提供；不要让其粘贴进 GitHub issue 或日志。
- 原执行环境直连报 Network is unreachable。走配置代理时 SSH 未返回 banner，握手超时；HTTP 面板超时，HTTPS 502。**这些只能证明本环境访问失败，不证明服务器本身坏了。**
- x-ui/3x-ui 版本、真实 URL base path、系统发行版、Xray 配额实体和数据库结构均未知。
- 没有订阅链接；UUID 能用于服务器内匹配客户端，但 VMess 分享串本身不含总配额或已用流量。
- App **没有实现设备注册或心跳上报**。OnlineMonitor 只读取数量，不能靠它生成在线统计。
- `server/` 是先前准备的纯 Python SQLite 心跳原型，**未部署，未验收，独立 dashboard 已被最新需求否定**。它的设备 TTL/session 隔离逻辑可参考，必须改为现有面板内集成、沿用面板登录权限。

## 4. 下一位 Codex 的执行顺序

1. 先确认环境能 SSH；拿到本会话外安全提供的访问资料。若仍受网络限制，不重复无效尝试，不声称已部署。
2. 只读检查系统、x-ui 版本/来源、服务路径、二进制或容器、端口、反代和数据库；确认是原 x-ui 还是 3x-ui。修改前备份二进制、数据库、配置和 UI 源码，设计可回滚部署。
3. 以固定节点 UUID 匹配唯一客户端的服务端配额。读取真实 upload/down/total/expiry，区分没有配额数据、无限额、用尽、过期；勿用手机本次计数推算服务器余额。不得改变现有 VMess 入站参数或清空计数。
4. 在现有 x-ui UI 中增加在线设备菜单/页面。若面板是内嵌前端的 Go 二进制，按版本取得匹配源码、构建与替换；不要假定磁盘上直接改 HTML 就生效。也可以同域模块集成，但必须在原面板中显示并沿用合适的管理鉴权，不能直接公开设备列表。
5. App 实现可见的上报说明与设备会话心跳：随机安装ID + 每次连接 sessionId，设备名称/型号、Android/App版本、上线时间、当前速度/用量。不要采集 IMEI、通讯录、文件或浏览内容；服务器来源IP来自连接本身。旧会话离线消息不能把新会话下线。
6. 建议每10秒心跳，30秒无心跳离线；连接成功立即上线、断开立即下线，崩溃/断网靠 TTL。只统计本 App，其他 VMess 客户端无法可靠获得设备名。客户端自报信息可伪造，不能作为真实身份或计费依据。
7. 提供两个权限边界：App 的只读在线数/本人配额与心跳权限；面板管理员的设备详情权限。不要把面板管理员密码/root密码装进 APK。内置客户端令牌可被逆向提取，必须权限最小化。优先 HTTPS，不能忽略证书校验。
8. 将真实接口写入构建私有资产，连接页自动刷新；不新增 App 配置入口。没有订阅可让只读流量接口返回相同 Subscription-Userinfo 头，或明确改造 QuotaMonitor 为服务端 JSON 合同，不要继续依赖实际订阅服务。
9. 从用户的私有签名备份恢复现有 JKS/密码。versionCode 至少3。生成最终 APK，核对原证书指纹并进行手机实测，给用户下载文件和现有面板入口。

## 5. 文件导航

- `app/src/main/java/com/gzy/qinglian/MainActivity.java`：连接页“连接概览”与测速 UI；不应添加接口设置。
- `TunnelService.java`：核心生命周期、TUN FD 转交、前台通知、每秒统计。后续在线上报应绑定该服务生命周期，不绑定 Activity 可见状态。
- `NodeConfig.java`：固定 VMess TCP/HTTP 配置构造、校验与统计策略。
- `SpeedTester.java`：代理 HTTPS、下载计算、取消与代际隔离。
- `OnlineMonitor.java`：只读数量接口读取，当前无真实端点。
- `QuotaMonitor.java` / `QuotaInfo.java`：服务端配额读取与边界解析。
- `app/src/main/assets/*.example.json`：不含真实值的构建示例；真实同名去掉 `.example` 的文件均已 gitignore。
- `scripts/prepare_dependencies.py`：固定上游依赖与 SHA256 验证，下载后构建无需改 Java。
- `scripts/verify_release_signature.py`：检查最终 APK 是否仍用原签名。
- `verification/`：原检查记录与公开证书。

## 6. 原签名与安全恢复

- alias：`qinglian`；RSA3072；私钥由用户私有备份保存。
- 原证书 SHA256：`2e90d97183fbe26c05a8bd67454b0a5d0f5c01633609a335fdff693a4774a870`。
- 备份中 `release.jks` 与 `release.properties` 必须一起保管。密码只在私有文件/Secret 中恢复。
- 原私有源码备份含实际 node.json 和 signing/；它不能整体上传这个公开仓库。
- 不要为方便 CI 提交 APK：它包含真实节点，可能泄漏 UUID。也不要提交已有私有源码 ZIP。

## 7. 需重点复查的工程风险

- Android foreground 生命周期、停止/启动竞态、网络切换、tun2socks 异常退出处理需要实机验证。
- 通知只显示本次连接计数，重连清零；服务端配额计数单独读取。
- 下载测速停止后，不允许过期回调更新新一次测试结果。测试地址被线路屏蔽时应显示失败，不更改代理路径测直连。
- 在线旧数据必须标明失败或过期，不能长期把缓存数量当实时值。
- `libtun2socks.so` 来自 v2rayNG 1.9.46 ARM64；新 Android 16KB page-size 设备兼容性尚未验证。当前用户 Android12，不能据此宣称所有新机可用。
- 原 `server.py` 缺少面向公网部署的完整限流和面板鉴权整合，只是原型，不能拿默认模板直接上线。

## 8. 验收清单

- [ ] 原签名可覆盖安装，内置唯一 VMess 可用且无配置入口。
- [ ] 通知栏速度和本次上传/下载实际变化，断开后核心/TUN/通知完整清理。
- [ ] 真实延迟/下载测试通过，取消有效，失败不回退直连。
- [ ] 连接页显示服务端真实剩余配额，无限/未知/用尽/过期准确。
- [ ] 两台安装设备连接后 App 在线数量和 x-ui 页面一致；一台断开/崩溃后正确下线。
- [ ] x-ui 内能看设备名称、型号、版本、IP、上线/活跃时间和用量；未登录不能看详情。
- [ ] 后台修改、断网、鉴权失败时 App 显示明确错误，不显示伪数据。
- [ ] 修改面板有备份和回滚方案，现有 VMess 入站与其他用户不受影响。
