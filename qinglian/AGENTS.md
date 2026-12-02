# 轻连 Android VPN 项目

本目录是用户明确要求新增并交接的独立工程；仓库根目录的 Redmi 游戏工具箱是另一个项目。只在本目录工作，不修改根目录原应用、java/ 或 decoded/。首先读 HANDOFF.md。

## 用户确定的需求
- 原生 Android，使用标准 Material 3（用户最新要求，已从 Expressive 改回），面板统一指定VMess/VLESS/Trojan/Shadowsocks兼容节点，并管理Hysteria2加速通道；App选择兼容/加速，节点参数由同一个面板管理。
- 2026-11-07 用户明确变更：三端允许导入另一台轻连面板服务器的配置，也可恢复构建时内置默认；不是导入第三方节点/订阅。账号凭据按服务器隔离，切换先断开并重新打开。管理端仍统一指定节点。公开新仓库不得包含真实接入码、签名私钥、旧Git历史或原服务器的管理脚本/主机密钥绑定。
- 连接页直接显示实时在线数量与服务端剩余流量，未知值必须显示待接入/不可用，不能伪造为 0。
- 通知栏显示本次上传/下载用量和实时上下行速度，每秒刷新。
- 在线设备详情必须直接整合到用户现有 x-ui 面板。不要把 server/ 中的独立仪表盘原型作为最终方案。
- 不存在订阅链接，勿再次把订阅链接当作前置要求；需要服务器只读 API。
- 应用分流可自由开关（默认关闭）；关闭时规则模式绕过大陆/私网，开启后采用黑名单（所选应用直连）/白名单（仅所选应用走VPN），名单独立保存；连接页规则/全局切换，全局忽略名单，修改后重连生效。
- 必须保留当前正式签名。不得生成新发布私钥替代；证书指纹见 verification/RELEASE_CERT_SHA256。当前已发布 versionCode 为22；发布状态以HANDOFF.md首节及verification记录为准，下一版从23起递增。
- 真实 VMess、服务器密码、面板凭据、签名私钥和密码禁止进入 Git 或公开日志。要求用户通过私密文件或 Secret 提供。

## 当前边界与验证
- 标准Material3、默认亮色、亮色图标、手动深浅色/系统、分流和真实API资产均已完成。最新状态首先读 HANDOFF.md。
- GitHub SSH正常；完整加密备份已验证，x-ui覆盖层已部署，真实HTTPS API/原登录/选择接口/权限边界已通过检查。
- App API CA仅限专用API，保留证书和主机名校验；不允许trust-all。node/profile/API地址、令牌、私钥保持忽略，禁止输出到日志。
- 修改根目录仅限用户要求的 `.github/workflows/qinglian-*.yml`；原Redmi工程不修改。
- 构建JDK17/SDK35/Gradle8.9；prepare_dependencies.py验证固定依赖，再assembleRelease testReleaseUnitTest lintRelease。原签名从私有路径导入，不新建发布密钥。
- 自动检查和真实部署记录见 verification/ROUTING_CHECKS.md。没有实机VPN/覆盖升级/两手机验证，不得夸大。

最新性能/稳定性更新及底部留白修复见HANDOFF.md首节。延迟采用官方核心API，不伪造数据；DNS必须经VMess，恢复需有预算、取消及代际隔离。

顶部与底部导航实时毛玻璃：v13统一小图CPU模糊，滚动坐标扣除ScrollView偏移，显示不可变位图；前台20Hz取样、相同像素不重复模糊，隐藏/后台停止。默认透明度92%、半径16dp，旧设置保留。最新记录见HANDOFF首节。

用户最新要求并排切换控件统一苹果玻璃滑块：GlassSegments用于规则/全局、黑/白名单、四个底部导航。保留点按、横拖松手提交与取消、原生RadioButton选中语义；标签层必须高于玻璃选中块，避免高光遮淡文字。

账号主连接及导出见server/ACCOUNT_API.md；必须保留永久域名采集的明确告知与同意，不能隐蔽采集。主连接、每周导出预留及账号累计用量三者不可混淆。导出备注传入节点、URI、面板和ZIP名，重试不得再次扣额。

账号独立页面；免登录访客每次手动连接64GiB，自动恢复保持同一会话，兼容/HY2共享限额且不记录域名。详见server/ACCOUNT_API.md。

关于页速度实验室默认全关；HY2 aggressive只给开启设备创建独立worker，普通/导出节点不改，64GiB访客/原配额继续执行。窗口有界、资源共享，不得承诺1Gbps或手机波动已解决。四路测速严格按总大小分摊，停止关闭全部请求。

v15默认服务器链路测速，经当前代理及原专用CA，需设备账号/访客凭据且原始peer限本机服务器；Cloudflare保留可选。不得直接请求后把直连速度冒充VPN速度。保留v14激进参数，停止测速不能在UI线程同步disconnect。详见HANDOFF首节。

v16已将HY2高性能移出实验室并设为加速通道默认；连接页可选保守，原参数不变。服务端私有labHy2键保持兼容，不要求服务器全局切换。运行中续租必须沿用启动Selection，界面修改仅下次连接生效，不能用新偏好误停当前节点。

## Ubuntu 桌面版

用户授权新增ubuntu/原生GUI，目标为wayne-hyperos4:ubuntu-to-go的Ubuntu24.04 amd64 GNOME/.deb ChatGPT。独立1.0.0-preview1版本，不递增Android versionCode，不用Android签名签deb，也不能通过APK更新接口发布deb。详见HANDOFF首节、ubuntu/README.md和verification/UBUNTU_CHECKS.md。

保留polkit固定root助手权限边界与隔离网络TUN验收。系统代理规则可绕大陆，TUN仅全局且节点必须同服务器；不得删除这个防循环限制而放行任意远端。ChatGPT本机OAuth回调须绕过代理，不禁用沙箱/TLS，不强杀用户实例。UI启动与本机核心就绪不等于远端已可用，须经现有服务器测速1字节验证。

Ubuntu preview2延续手机版Material3配色，类似FlClash的宽屏左栏+双栏，窄屏底部导航；简约为第一版传统桌面标签页/下拉框/完整表单，持久化且切换不能重建连接、改变选项或丢失输入。真实本应用stack毛玻璃在GTK帧绘制后采样、小图高斯/像素复用/约12Hz，隐藏停止；依赖gi-cairo/cairo/Pillow。六页面与原生单选辅助语义、鼠标/键盘、账号告知仍保留。不得把GUI连接状态fixture说成真实公网VPN验收。

v17新增实验室双HY2（默认关，最多2条/同凭据/同额度）；正式TCP协议对照（面板默认/VLESS TLS/Trojan TLS）、可选VMess/VLESS Mux并发4、TCP60/20秒保活、自动选择（默认关，512KiB启动对照/空闲45秒验证/连续3失败/3分钟冷却/10分钟最多2切换）。全部Selection固化，自动选TCP也保留原HY2参数请求，不重置访客会话或配额，不承诺单连接叠加/无缝/固定带宽。NodeConfigCli复用精确App配置，真实双通道与公网小流量检查见新workflow/channel_smoke.py。

## Windows 桌面版

用户授权windows/独立Qt GUI与中国移动网络兼容，先读HANDOFF首节。Windows版本独立，不套用Android签名或更新接口。固定CDN控制入口/原专用CA、默认兼容和同一会话自动回退；不将GitHub运行器测试冒充中国移动现场验证。系统代理不等于TUN，不修改全局WinHTTP/系统信任/防火墙。用户后续明确授权可选TUN：仅固定哈希的Wintun/tun2socks与提权助手创建本应用适配器/临时路由，固定同服务器节点及物理直达豁免，禁止任意命令/路由输入；SID限权管道、对端PID/映像校验、父进程心跳和反序清理必须保留。Windows V2Fly专用CA出站必须disableSystemRoot=true且allowInsecure=false，不能关闭TLS检查。非阻塞probe.py覆盖取消、总截止和真实1字节验证。DPAPI凭据/用户ACL、单实例/崩溃代理恢复、Job Object核心清理必须保留；原生日志只允许公开loopback夹具诊断，不得记录生产配置或凭据。完整Windows平台、五协议、GUI、生产CDN/4MiB通道、打包后守护/安装/卸载验收后再发布。

Windows最新公开preview6，下一版至少preview7；面板SSH已部署，仅HTTPS配置owner会话连接本机22，详见server/SSH_TERMINAL.md，不开放任意主机/命令执行API。

Windows后台统计与更新轮询必须独立于前台working锁，不得阻挡连接或清除账号任务状态。关闭窗口默认驻留托盘，明确退出/更新须request_exit；无托盘时正常退出。两种面板更新边界、固定Release来源与父进程文件身份校验见server/WINDOWS_UPDATES.md；禁止向TUN提权助手传更新命令。

域名443/WSS数据桥接已部署，Android21重连自动取WS；桌面Windows/Ubuntu最新preview6系统代理申请cdnCompatibility:true，TUN必须false。保留原worker认证/计量/告知及原后端私有CA，不能为修移动网络放宽TUN任意地址限制或把HY2 UDP宣称经普通CDN。手机现场结果待用户确认，详见server/CDN_TRANSPORT.md。

Android22已发布原签名。WS冷启动验证单次15秒，仅1字节可恢复失败最多重试一次，复用核心和会话；对照不重试、稳态短预算/取消/严格TLS保持。失败码只用固定类别，不把H-VERIFY当作已证实UDP限制。用户移动现场需安装22复测，勿宣称已恢复。

Windows preview8 已正式发布并推送，下一版至少 preview9。用户明确授权可选 Codex 侧边浏览器直连：固定本地 PAC 保留 OpenAI 代理，TUN 按完整四元组/PID/用户/WindowsApps 映像和父进程精确本地 PAC 启动参数放行普通网页，不是全放行同名进程。默认关，TUN 就绪后切换系统代理并保留原恢复守护；PAC 加载前及未匹配进程继续代理，恢复按钮须立即关闭直连 socket 且不能被迟到的启动覆盖。保留 ECH/TLS/沙箱、无浏览记录上传；引擎固定 Go1.23.12 和 browser_pins.py 摘要，改 Go 产品代码必须重算并通过 Windows 可复现哈希验证。只推程序更新、需断开并由用户确认重启，不能把程序代码塞进 UI 热配置。详情见最新 HANDOFF 和 WINDOWS_BROWSER_PID_20261128。

Windows 最新正式预发布为 preview9，下一版至少 preview10。WinINet 刷新可能异步归一化 AutoDetect，代理所有权/恢复检查不得再对该镜像字段做严格原始字典相等；启用、地址、PAC、绕行仍严格保护外部配置。Windows 本地启动错误须固定分类，不透传原始异常/URL，也不把 TUN/代理切换全部误报 S-NETWORK。打包后的浏览器模式真实注册表切换/恢复与包内引擎启动测试是发布门禁之一，保持 CI 不接管默认全局路由。详见最新 HANDOFF 和 WINDOWS_SNETWORK_20261129。

Windows 最新正式预发布 preview10 已发布并推送，下一版至少 preview11。WindowsApps 下 Codex/ChatGPT 通过当前用户注册包+AUMID/Windows激活接口启动，不直接 Popen 受保护EXE，不改ACL、不提权浏览器；原PAC参数完整传递，旧安装版本路径应解析当前注册版本。普通EXE需处理冻结程序DLL目录干扰，显示安全固定B-*启动码。打包后真实注册MSIX激活/参数/PID测试与既有全套门禁都须保留，夹具仅CI运行并清理测试包/临时签名证书，不更改用户TLS根信任。见最新HANDOFF与WINDOWS_STORE_LAUNCH_20261129。

iOS preview1/build1已发布待证书重签IPA，下一版至少preview2/build2。独立ios/原生SwiftUI+Packet Tunnel，先读ios/AGENTS.md和README/SIGNING。不是已签名可安装包，不得冒充iPhone真机验收；需同团队主App/扩展匹配描述文件与packet-tunnel-provider能力。保留严格TLS/私有CA范围、Keychain隔离、永久域名告知与原guest额度、代理强制1字节验证、后台续租和停止边界。完整设备/模拟器构建与IPA检查是发布门禁；不启用内存过大的激进/双HY2。原始Release在维护仓库，公开源仓库文档链接它，不得把失败的额外镜像称为成功。见最新HANDOFF和verification/IOS_PREVIEW1_CHECKS.md。

Windows最新preview11已发布并通过原面板推送，下一版至少preview12。用户授权的skipConnectionCheck默认关闭、本地持久化并启动快照，只跳过启动网络探测（包括TUN后二次），显示“已启动 · 未验证链路”；不得跳过节点/API证书、核心/端口、UAC/TUN、取消、配额与原会话续租。共享verify_connection钩子默认仍验证，Ubuntu没有新开关。不能将网络未验证显示为已验证；此逻辑需程序下载重启，不是UI热配置。默认正常探测和完整平台/GUI/真实通道/打包/升级安装门禁继续保持，不得为发布而打开旁路。详见最新HANDOFF与WINDOWS_SKIP_CONNECTION_CHECK_20261203。
