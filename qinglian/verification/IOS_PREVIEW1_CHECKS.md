# iOS preview1：构建、签名与交付验收

用户要求制作iPhone版、交付IPA并提供证书重签教程；已确认使用现有签名服务。不能代用户假定证书具备Network Extension权限。默认主ID com.gzy.qinglian.ios，扩展ID为主ID+.PacketTunnel，两个描述文件须同团队并保留packet-tunnel-provider。

## 实现

原生SwiftUI/iOS17+、独立Packet Tunnel扩展、sing-box1.14.6/Go1.26.0/gomobile0.1.13，保守HY2低内存构建。兼容VMess/VLESS/Trojan/Shadowsocks与HY2；保留Google/GitHub头像/OpenAI/UDP443经兼容出口。大陆规则固定版本及SHA256。原生材质、亮暗/系统、独立账号、服务器JSON导入、可私有构建内置面板、账号Keychain隔离、原永久域名告知与访客64GiB。账号导出、任意App分流、激进/双HY2、按需自动连接和代码热更新不在首版。

控制面HTTPS与节点证书均严格校验，私有CA仅限对应API/节点；不装系统根CA、不降级HTTP、不透传原始异常或凭据。原面板API、账号、节点和配额沿用。原有SSH仅用于显式构建读取App bootstrap/公开CA，没有部署或重启服务器。公开源码无内置真实接入码。

隧道通过本地混合代理、首条probe规则强制代理，再验证原服务端1字节响应，成功后才完成NE启动。网络变化来自NWPath和getifaddrs，TUN双栈、DNS拦截与域名引导DNS防循环；不通过私有API绕过签名限制。15秒原会话续租，变更/配额不足/连续3失败停止。设备ID为Keychain随机值，不能声称不可变硬件ID或读取IMEI。

## 已完成验证

- 本地Go测试：HTTPS入口拒绝、真实loopback CONNECT代理转发/目标鉴权、受信任CA成功及系统根不信任该证书时拒绝。
- Swift安全/五协议/全局和规则/保守HY2兼容配置测试，与原生核心配置检查通过（早期Shadowsocks不支持TLS/WS已明确拒绝，修正后通过）。
- 本地签名描述文件测试3项：精确证书与显式Bundle ID、过期/缺权限/通配符/AppStore-only拒绝，以及证书不匹配拒绝。未获得Apple签名材料，不能称为已签名或已在iPhone安装。
- Apple SDK真实iPhone主应用编译检查46275996428成功。
- 构建依赖纠错：最初gomobile绑定运行时未留在模块图，已用tools.go和0.1.13固定；随后框架完成，但只抽取XcodeGen可执行文件漏掉SettingPresets，出现空PRODUCT_NAME与资源冲突。现保留完整已验证分发包和预设，显式产品名、许可证目录按文件夹保留层级。没有跳过失败门禁或发布残缺IPA。

## 完整构建与发布

最终完整构建46318792968成功，维护产品源码3e93e33；公开无预设服务器构建46318798733成功，产品源码02cf0bd。设备arm64与模拟器均完成构建，IPA结构/规则集/无签名材料检查通过，随后发布Release。46317895605曾被Swift两个NWPath类型歧义阻止，修正后46318324141发现静态核心需要UIKit/libresolv，补齐系统依赖后全部通过，没有删除扩展或跳过构建门禁。

公开源码和签名教程已同步，文档提交2f324d8。官方内置版发布在维护仓库：[qinglian-ios-v1.0.0-preview1](https://github.com/gaozhenyang56-blip/redmi-game-toolbox-port/releases/tag/qinglian-ios-v1.0.0-preview1)。Cloud本地尝试向公开源码仓库额外镜像时uploads端点401，未切换凭据或绕过权限；公开仓库文档已改为链接现有原始Release，不宣称镜像成功。额外Release无可见发布记录，删除临时ID返回404，未删除任何已有正式发布。

IPA为Qinglian-1.0.0-preview1-ios-arm64-unsigned-resign.ipa，18,699,233字节，SHA256 ce67f6e6e3408212b47d96bae7c0fc253fec5900eea43b46a685ad6563449040。完整下载后SHA256匹配，重新打开ZIP核验CRC、两个Mach-O arm64和执行权限、Packet Tunnel扩展标识、两份srs规则、内置面板bootstrap存在、无.p12/.mobileprovision/.jks等签名材料。私有接入配置未输出或进入源码。构建成功仍不等于用户iPhone上的签名和VPN现场验收；必须保留此边界。
