# 轻连 Windows 版

Windows 10 1809+ / Windows 11，x64。原生 Qt GUI，内置 V2Ray 5.54.2、Hysteria2 2.13.0 和 Temurin JRE17；无需另装 Python/Java。与原面板共用账号、流量和独立节点。

安装：运行 `Qinglian-1.0.0-preview6-windows-x64-setup.exe`，仅安装当前用户，不要求管理员权限。便携版解压整个 ZIP 后运行 `Qinglian.exe`，保留 `_internal` 目录。更新前先退出旧轻连。卸载保留账号/偏好；数据在 `%LOCALAPPDATA%\Qinglian`。本版未提供 Authenticode 签名，请核对 Release 随附 SHA256SUMS，不冒用 Android 签名。

界面采用 Windows 11 Fluent 风格：Segoe UI Variable 字体、图标侧栏、蓝色强调、紧凑设置卡片和原生标题栏/Snap。Windows 11 22H2+、开启透明且未启用高对比度时请求原生 Mica；可关闭窗口材质，Windows 10 使用纯色。Qt实现，未改为WinUI3；Windows 11材质外观尚需实机确认。

## 中国移动网络

默认“兼容”，因为用户已确认同一移动网络 Android 兼容通道可连接、HY2 不可连接。固定 `https://gaozy.tech` CDN 用于控制 API，保留严格 CA/主机名校验和原IP443/11452备用，不跟随重定向、不重放已可能发送的POST。CDN 不是 HY2 数据通道。HY2 为 UDP，普通 CDN 不能使被限制的 UDP 恢复。

可选择 HY2 高性能/保守，或“自动”。自动仅在首次 HY2 核心/链路验证超时等适用错误后尝试兼容，沿用同一账号/访客会话，不重置 64 GiB。HTTP权限/配额、证书、profile失败不作为UDP故障回退；不隐瞒真实通道。运行中断线会显示失败，需要重连，不承诺无缝。连接成功必须通过当前代理、原专用 CA 和真实 1 字节服务器响应验证。HY2首次读取预算12秒/总15秒；普通3秒/总8秒，取消与截止关闭验证套接字。

没有中国移动出口的实机测试，无法保证每个地区、时段和热点均可连。独立公网测试与模拟 UDP 超时用于验证客户端行为，不应描述为运营商现场验收。如果兼容也不可用，需要新的数据线路/中转；仅更新客户端或给控制API加CDN不能保证解决。

## 界面和使用

- 连接、测速、分流、账号、ChatGPT、关于六个页面；Windows 11 Fluent 风格、亮暗/系统、简约侧栏、页面动画和托盘。
- 系统代理模式支持规则/全局；新增可选 TUN 全局接管，使用官方 Wintun 驱动与 tun2socks，首次需确认 Windows 管理员授权。TUN 强制全局并接管 IPv4/IPv6，仅支持同服务器节点；服务器IP保留物理网络直达，断开/父进程退出清理自建路由、DNS和适配器。不修改原物理网卡DNS或防火墙，不提供按应用黑白名单或断网保护。
- 访客免登录，明确告知后每次手动连接64GiB，不记录域名。账号需明确同意服务器永久记录连接域名/时间，再登录或注册。设备摘要由Windows用户SID和MachineGuid加盐哈希生成，不上传原值。账号凭据由当前用户DPAPI加密；本地目录仅当前用户和SYSTEM访问，管理员仍可取得本机控制权。
- 账号累计用量与周导出256GiB分开显示。VMess/VLESS/Trojan/Shadowsocks/HY2 导出可选备注，独立节点7天过期；失败后保留幂等申请，使用相同参数重试避免重复扣额。ZIP含节点凭据。
- 自定义1..2048MiB下载测试，数据必须经实际代理到服务器，计入额度；测速失败不直接判定VPN掉线。
- ChatGPT先用兼容。可检查三个HTTPS域名，或打开网页版。完整退出桌面ChatGPT后选择exe，启动为该进程附加显式代理和WebView2参数，不关闭TLS/沙箱；安装形式不同可能忽略参数，原运行实例不会被强杀。HTTP403不是登录成功。
- 断开恢复原WinINET系统代理及PAC设置；独立管道守护恢复GUI崩溃，Job Object限制核心生命周期。其他程序已接管的代理配置不覆盖。不修改全局WinHTTP、系统证书或防火墙；仅启用TUN时临时创建本应用路由与适配器。

## 开发和许可

共享 `../ubuntu/runtime.py` 的API/路由/链路验证代码和 `NodeConfig.java`，Windows适配在 `win_platform.py` / `client.py`。构建在Windows执行：

```powershell
python -m pip install PySide6==6.8.3 pyinstaller==6.11.1
python qinglian/windows/build.py --assets <private-bootstrap-directory> --output <delivery-directory>
```

构建机需要JDK17+和Inno Setup6，包内已带独立JRE。依赖二进制URL及SHA256固定，原管理员/SSH/Cloudflare/用户会话/Android私钥不打包。App引导token与手机/Ubuntu一样可提取，权限边界由服务器控制。源码GPL-3.0；Qt/PySide6动态库及OpenJDK等许可证和对应源码地址随包。完整CI含Windows DPAPI/注册表恢复/Job、真实原生五协议、GUI、生产CDN/三通道与同会话回退；没有移动网络现场或真实ChatGPT账号登录验收。

TUN CI只在保留测试前缀验证真实IPv4/IPv6转发、管理员助手和清理，绝不接管GitHub运行器的默认路由。全局路由计划、固定服务器豁免与输入边界另行检查；用户真实Windows全局切换、UAC交互和中国移动出口仍需现场验收。

## 面板热更新（preview5起）

关于页可检查更新，并可关闭“接收面板界面配置”。面板 App更新页新增 Windows 区：强调色、舒适/紧凑密度、公告和窗口材质许可，每60秒前台同步，保持连接和表单，不执行脚本；本地亮暗、简约和材质关闭偏好优先。离线保留上次有效配置，失败不会占用连接任务。

程序更新在面板输入本仓库已发布版本（例如1.0.0-preview6），服务器从固定官方Release下载免安装ZIP及SHA256SUMS，校验后向客户端发布；不接受任意下载地址。客户端下载只使用原固定API/CDN、严格TLS、不跟随重定向、校验大小/哈希/版本/资源及安全归档路径。下载和重启须用户确认，必须先断开VPN。独立非提权助手等待旧程序退出，只替换Qinglian.exe和_internal，保留卸载程序、账号和设置；新版启动回报前保留备份，文件替换或新版启动失败尝试回滚。安装版和免安装版采用相同ZIP更新方式；不可写的安装目录会失败并保留旧版，不自动提权。不是无重启执行代码，也不是断电后必然可恢复的事务。首次需手动安装preview5，preview4及以前没有更新接收器。

关闭窗口默认驻留托盘，保持当前连接；右键托盘图标可打开、断开或退出。关于页可关闭此行为，系统没有可用托盘时窗口正常退出。程序升级和明确退出始终清理连接后完整退出。图标按用户要求采用2dust/v2rayN的蓝色图标，固定来源提交与SHA256在assets/UPSTREAM.json，GPL-3.0许可随包提供；应用名称和服务仍为轻连。

系统代理模式默认申请域名443/WSS兼容数据通道，以避免直接依赖源站高端口。TUN仍明确申请原IP直连节点，保留固定服务器绕行和原路由保护；CDN不能代理HY2 UDP，不保证移动网络HY2可用。

## Windows preview8：Codex 侧边浏览器直连

连接页开启 TUN，在 ChatGPT 页勾选“自动识别 Codex/ChatGPT 浏览器 PID”后重新连接。然后完全退出 Codex/ChatGPT，选择其 exe，点击“为 TUN 浏览器直连启动”。默认关闭，不强杀用户程序；已经运行的实例可能忽略新参数。

采用浏览器原生 PAC + TUN PID 识别。固定本地 PAC 将 OpenAI、ChatGPT、oaistatic、oaiusercontent、Auth0 域名送到本地代理（没有 DIRECT 兜底），普通网页使用 DIRECT。TUN 初始全部代理，只有本地 PAC 已被加载，且连接所属的网络服务 PID / Windows 用户 / 安装路径 / 父进程 PAC 启动参数匹配时才直连，其他程序继续代理。PID 重启后重新识别，不手动填写数字。

启动只为该实例移除继承的显式代理环境，并设置 `--proxy-pac-url=http://127.0.0.1:端口/随机值/browser.pac --disable-quic`。保留 ECH、TLS 证书校验、沙箱，不解密 TLS 或读取网页首包。浏览器 UDP 443 回退 TCP；其他 UDP 仍代理。仅识别当前 Windows 用户在 Program Files/WindowsApps 安装的 OpenAI Codex/ChatGPT，其他安装路径保持代理。

连接期间临时关闭本用户系统代理/PAC，让 TUN 获得原始连接 PID；断开、退出或崩溃后恢复原值。其他软件改过的代理配置不会被覆盖。“恢复全部代理”关闭已有直连连接，新连接恢复代理，不重启整个 VPN；重新开启需重连。该模式不是断网保护。

PID 和聚合计数仅本机显示；PAC 不记录或上传请求。网页直连数据不会计入 VPN 服务器流量。主要由 OpenAI Codex（AI）依维护者需求开发。

引擎 `browser_tun/` 使用 Go 1.23.12、`GOOS=windows GOARCH=amd64 GOAMD64=v1 CGO_ENABLED=0`、`-trimpath -buildvcs=false -ldflags="-s -w -buildid="` 构建，并按 `browser_pins.py` 的固定 SHA256 校验后提权运行。底层 tun2socks v2.6.0、Wintun 0.14.1 及既有核心锁定；不开放任意命令、目的路由或远程 PAC 输入。

## Windows preview10：商店版直连启动修复

WindowsApps 中的 Codex/ChatGPT 不再直接运行受保护目录内的 EXE，而通过当前用户已注册应用的 IApplicationActivationManager 启动；保存路径里的旧版本号不影响查找当前安装版本。向注册应用传递相同的 PAC 和禁用 QUIC 参数，不修改 WindowsApps 权限，不提权启动浏览器。普通 EXE 则临时清除 PyInstaller 的 DLL 搜索目录后创建进程。请完全退出旧 Codex，再点击直连启动。

启动失败显示 B-PATH / B-PACKAGE / B-METADATA / B-ACCESS / B-ELEVATION / B-ACTIVATE / B-START 与必要的数值错误码；不输出原始路径、配置或异常正文。注册应用激活与含空格参数传递通过一次性 Windows MSIX 夹具验证；不等于用户当前 Codex 安装和网络现场验收。安装测试夹具仅允许 GitHub Windows CI，在退出时清理，产品运行不会安装测试应用或证书。

## Windows preview11：可选跳过启动网络探测

连接页勾选“跳过连接可用性检测（不因检测超时中断）”，下次连接生效，默认关闭并本机保存。兼容/HY2和系统代理/TUN均支持；显示“已启动 · 未验证链路”，不能把本地核心启动成功称为已经验证网络。自动模式不会因为已跳过的远端探测超时切换通道；原本地失败回退、核心存活/取消/代理恢复/同会话配额续租保留。

只跳过启动阶段的网络可用性请求，不关闭控制API的请求截止、TLS证书/主机名验证、核心端口就绪检查、TUN权限/启动截止或服务端额度限制。测速仍需独立发起，不受此开关影响。Ubuntu没有新增开关，默认探测行为保持。通过原面板下载程序更新并确认重启，不能仅推UI热配置。
