# Windows preview10 商店版直连启动（2026-11-29，北京时间）

用户在 preview9 的“为 TUN 浏览器直连启动”遇到“操作失败，请检查连接”。旧代码对所有路径直接 subprocess.Popen；非 RuntimeError 的 Windows 启动异常在 GUI 中被替换成通用提示。用户确认当前选择的 Codex 路径仍位于 WindowsApps。未取得用户本机原始 WinError，不能宣称已经确认具体拒绝码。

## 修改

WindowsApps 下已知 OpenAI 包名先查询当前用户的已注册 AppxPackage 与 manifest，通过 IApplicationActivationManager 按 AUMID 启动；保留 PAC / --disable-quic 参数，并能从旧版本路径找到当前注册版本。输入路径不插入 PowerShell 脚本，不更改 WindowsApps ACL，不提权启动浏览器。固定系统 PowerShell 和模块目录，避免继承 PowerShell Core 模块影响 Windows Appx 查询。

普通 EXE 创建进程时设置程序所在工作目录，并临时清除 PyInstaller DLL 搜索目录后恢复。失败显示固定 B-PATH / B-PACKAGE / B-METADATA / B-ACCESS / B-ELEVATION / B-START / B-ACTIVATE 与数值码，不显示原始异常、路径或配置。保留原 PID/用户/映像/父进程 PAC 校验、OpenAI 代理、ECH/TLS/沙箱、恢复守护与权限边界。

## 验证与发布

本地 launcher4项、client17项（5项仅Windows跳过）、真实JavaScript PAC2项、浏览器代理3项通过。Windows快速验证46233379431成功：一次性已签名 MSIX 桌面应用真实激活，PAC参数/含空格输出路径精确保留，实际进程PID与返回值一致。此前夹具失败来自 CI 继承 PowerShell Core 模块目录，已固定系统模块路径并复测通过。夹具仅允许显式GitHub Windows CI，退出清理测试包与临时签名证书，不在用户正常启动运行，不修改TLS根证书。

完整构建46233616386成功：原PID/四元组与隔离TUN、平台/DPAPI/恢复、五协议、GUI、真实CDN四条4MiB计量路径、两个安装包、打包后注册MSIX真实启动/参数交付、浏览器注册表恢复/引擎、IPv4/IPv6 TUN、包内更新、安装/卸载和Release发布均通过。公开Desktop46233598799及Android/面板46233598833均成功（Android外部Maven429重试，未改Android代码）。面板推送46234131061成功：原owner入口导入官方preview10，manifest版本正确，CDN完整下载大小/SHA256/原生资源哈希全部通过。没有重启面板或修改服务器节点、账号、配额与UI热配置。维护产品代码07a3a13及测试提示断言修正bde905a；公开源码9f67ee0。首轮46233409112被旧提示断言阻止，修正断言后重跑，没有跳过检查。不替代用户当前 Codex 安装和网络现场验证。使用时须完全退出已有 Codex，再从轻连专用按钮启动，防止旧实例忽略新参数。


## 下载文件

https://github.com/gaozhenyang56-blip/redmi-game-toolbox-port/releases/tag/qinglian-windows-v1.0.0-preview10

- setup：117613112字节，SHA256 `dd7fdeaf819d855d839a1739e0f78e41db41067bb5cb62614b4aa3d45f43e99f`。
- portable：136348242字节，SHA256 `0d5fd62bbde5204bbad6f8afd7988d1271f2e02c7408a47ee765e0c030f0a424`。
