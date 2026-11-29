# Windows preview9 S-NETWORK 修复与推送（2026-11-29，北京时间）

用户反馈启用浏览器直连、同意管理员授权后 S-NETWORK。已在真实 Windows 注册表复现：WinINet 刷新后仅 AutoDetect 与写入的期望值不同，preview8 的 enable_tun_only 严格全字典比较误判所有权丢失，并在公共 proxy 阶段被统一映射为 S-NETWORK。

初次诊断 46095018149 明确记录不同字段仅 AutoDetect，proxy-switch 失败；修复后 46095232285 的真实写入、切换、原配置恢复，以及实际发布 v8 内浏览器引擎启动/enable/封闭 disable 均成功，默认路由保持。日志不记录实际代理/PAC 内容或生产配置。

修复仅容忍已知 AutoDetect 镜像归一化（0/1 DWORD 或缺失），代理启用、地址、PAC、绕行字段仍严格检查，真实外部代理变化不覆盖。保留同一恢复守护。新增固定本地错误分类，区分 TUN 授权/驱动/地址/路由/DNS、代理状态/被修改/写入，以及 TUN 后的代理验证；不把原始错误或地址直接显示到 UI。

补充 mock Windows 字段归一化与外部代理变更保护回归，并新增打包后 --browser-self-test（仅显式 CI Windows 环境可运行）：真实注册表 enable→TUN-only→restore、同一恢复守护、包内固定摘要浏览器引擎启动/控制、原默认路由保持。仅启测试适配器，不给共享 CI 添加全局接管路由。生产 Network.start 复用同一个 start_engine 路径。

## 发布与推送

- 维护发布代码 110ce2b；公开 main 74d6db4。
- 46095381475 最终成功：Go/PID/PAC、平台/DPAPI、五协议、GUI、原 IPv4/IPv6 Wintun、真实 CDN 四条共4MiB计量路径、完整安装包、打包浏览器回归、更新/安装/卸载及 Release 发布。
- 第一遍真实高性能 HY2 临时 profile 分配阶段未通过；相同代码重新验证后所有通道通过，未修改配额/原节点/服务器设置。不是跳过发布门禁。
- 公开 46095388770 Windows/Ubuntu 成功；46095388762 Android/面板最终成功（Android依赖 Maven429，重试后通过，未改 Android）。
- 46231259813 已从官方 Release 导入原面板，并确认 manifest 为1.0.0-preview9、严格 CDN 完整下载、大小/SHA256/资源哈希。原 UI、账号、节点和服务器二进制保留。

下载：https://github.com/gaozhenyang56-blip/redmi-game-toolbox-port/releases/tag/qinglian-windows-v1.0.0-preview9

- setup：117591844 字节，SHA256 ae2407000b87e219590fb3d536fe3d330250cc51c14c4016c7af42a02d0383dd。
- portable：136326488 字节，SHA256 661f04ca9ce606df08dbdcb435b67e6be02446ccb9f242f4d8a30f30285a3346。

用户在“关于→检查更新”断开后下载并重启，保留设置；重新连接 TUN。侧边浏览器直连仍需完全退出 Codex，再通过专用按钮启动以应用本地 PAC。真实用户本机仍待重连确认；不宣称已替用户电脑完成现场验收。
