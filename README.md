# NFSMW2012 Recomp · macOS & iOS ARM64

[![Latest release](https://img.shields.io/github/v/release/hankaiyanh-dot/NFSMW2012-Recomp)](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/latest) ![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20iOS%20ARM64-blue) ![Renderer](https://img.shields.io/badge/renderer-Metal%20%2B%20MetalFX-purple)

**Latest macOS release / macOS 最新正式发行：R5.0 Mac Final (v5.0.0) — 2026-12-17**

**[下载 R5.0 / Download installer ZIP · 130.89 MB](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/download/v5.0.0/NFSMW2012-Installer-R5.0-Mac-Final.zip)** · [Release notes](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/latest) · [Website](https://hankaiyanh-dot.github.io/NFSMW2012-Recomp/) · [安装指南 / Setup](docs/R5.0-MAC-GUIDE.md) · [Changelog](docs/R5.0-MAC-CHANGELOG.md)

R5.0 Mac 版是《极品飞车17：最高通缉》Xbox 360 版的非官方离线转换工具，原生 ARM64、直接 Metal 渲染。不含游戏，需自备兼容原版 ISO。

R5.0 Mac is an unofficial offline converter for Need for Speed: Most Wanted (2012), Xbox 360 edition, using static recompilation for native ARM64 execution and direct Metal rendering. No game is included; supply your own compatible original ISO.

## Choose your platform / 选择平台

| Platform | Recommended download | Status |
| --- | --- | --- |
| Apple Silicon Mac | [R5.0 installer ZIP](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/tag/v5.0.0) | Current macOS release |
| iPhone, iOS 18+ | [V7.4 iOS 18 IPA](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/download/v7.4.0-beta/NFSMW2012-V7.4-iOS18-Core-QA-unsigned.ipa) | Unsigned beta; device testing needed |
| iPhone, iOS 26+ | [V7.4 iOS 26 IPA](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/download/v7.4.0-beta/NFSMW2012-V7.4-iOS26-Core-QA-unsigned.ipa) | Optional alternate target; no proven performance advantage |

[Device compatibility / 设备兼容性](docs/DEVICE-COMPATIBILITY.md)

## iOS V7.4 Public Beta / iOS 技术预览

**[iOS V7.4 Pre-release / 预发行说明](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/tag/v7.4.0-beta)** · [iOS 18+ IPA](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/download/v7.4.0-beta/NFSMW2012-V7.4-iOS18-Core-QA-unsigned.ipa) · [iOS 26+ IPA](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/download/v7.4.0-beta/NFSMW2012-V7.4-iOS26-Core-QA-unsigned.ipa) · [安装指南 / Installation](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/download/v7.4.0-beta/V7.4-iOS-Installation-zh-en.md) · [SHA-256](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/download/v7.4.0-beta/SHA256SUMS.txt) · [真机反馈 / Device feedback](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/issues/new?template=ios-compatibility.yml)

**软件源 / Sideload sources:** [AltStore Classic JSON](https://hankaiyanh-dot.github.io/NFSMW2012-Recomp/ios/source-altstore.json) · [SideStore JSON](https://hankaiyanh-dot.github.io/NFSMW2012-Recomp/ios/source-sidestore.json). 在对应客户端的 Sources 页面粘贴 URL。Feather 可尝试同一 AltStore Classic 源；已使用其公开 AltSourceKit 解码模型在 macOS 离线解析两份公开 JSON（仅适配 macOS 颜色 API），没有真机导入、签名、安装或运行验证。/ Paste the appropriate URL in your client's Sources tab. Feather supports AltStore-style repositories; its public AltSourceKit decoder parsed both live JSON files in an isolated macOS check (macOS color API adaptation only). No physical-device import, signing, installation, or launch has been validated. Not an AltStore PAL release.

未签名、需自备合法兼容 Xbox 360 ISO；两份为不同构建目标及独立 Bundle ID，iPhone 真机未经验证。iOS Simulator 对应版本完成真实赛事，23.60 Native Guest FPS、1% Low 15.32、P99 53.39ms；30 FPS 和连续60分钟目标未达。本次是 Pre-release，不影响 R5.0 Mac Final。

Unsigned; use your own legally acquired compatible Xbox 360 ISO. Different deployment targets and bundle IDs. No physical iPhone validation. Native guest performance in the completed Simulator race was 23.60 FPS / 15.32 FPS 1% low / 53.39 ms P99. Neither native 30 FPS nor 60-minute driving targets are met. The pre-release does not supersede macOS R5.0.

[iOS FAQ / iOS 常见问题](docs/V7.4-IOS-FAQ.md) · [macOS FAQ](docs/R5.0-MAC-GUIDE.md#faq--常见问题) · [Media compatibility / 镜像兼容性](docs/R5.0-MAC-GUIDE.md#media-compatibility--镜像兼容性) · [Media kit / 宣传资料](docs/MEDIA-KIT.md)

## macOS features / Mac 功能

- Native ARM64, direct Metal, MetalFX spatial upscaling
- Offline conversion with bundled tools; keyboard and controller options
- Graphics settings, AA, sharpening, anisotropic filtering, save support
- English and Traditional Chinese

## Download channels / 下载渠道

R5.0 is the current standalone offline installer. The repository's Homebrew Cask still installs the legacy R3 converter, not R5.0. For the current release, use the ZIP linked above. / 当前推荐直接下载 R5.0 ZIP；仓库内 Homebrew Cask 仍为旧版 R3，不等同于 R5.0。

Official R5.0 ZIP SHA-256: `99614aafeb6d421709631be476b708f06438cd281094c6174f028adaa2c2c9ba`.

## macOS installation / Mac 安装

1. Download the R5.0 installer ZIP from Releases, not the automatic Source code archive.
2. Extract and open the installer. Select a compatible Xbox 360 ISO and a new output directory.
3. Wait for offline conversion, then launch the generated NFSMW2012 Metal.app. Keep the ISO accessible during play.
4. Back up saves before upgrading. See the [full guide](docs/R5.0-MAC-GUIDE.md).

下载 R5.0 安装包并解压，运行安装器，选择兼容 Xbox 360 ISO 和新输出目录。转换完成后打开生成的游戏 App，游玩期间保留 ISO，升级前备份存档。

| Requirement / 配置 | R5.0 |
| --- | --- |
| Platform | Apple Silicon ARM64 |
| macOS | 15+ build target; tested on 27.2.1 only |
| Free space | At least 5 GiB excluding ISO |
| ISO | Compatible Xbox 360 original disc image; installer validation required |

## Verified results / 实测

| Metric | Result |
| --- | --- |
| Average FPS (720p) | 59.98 |
| 1% low | 46.93 FPS |
| Peak physical memory | 2.130 GiB |
| Offline conversion | 200/200 units, 124.66 s |
| Automated tests | 40/40 passed |
| ARM64 binaries checked | 21 |
| Save reload | 22,460 SP |

FPS and memory are from a 51-second matched race-entry/start window on one developer Mac, not a full-session or cross-machine guarantee. An earlier FsD build completed a race; the final converted app reloaded its save successfully.

## Known issues / 已知问题

Rare invalid task callback crashes, occasional long frames, stalled rendering, unresponsive menus and missing/incorrect geometry remain possible. Continuous 60-minute driving, physical 4K and a second clean Mac have not been verified. R5.0 is a public maintenance release, not a claim of full stability.

仍可能出现偶发闪退、长帧、渲染卡住、菜单无响应及局部模型异常。未验证连续60分钟实驾、物理4K和第二台纯净Mac。

## Roadmap / 维护计划

- macOS: maintenance and demand-driven updates. With active player feedback, aim for weekly minor updates and monthly major updates where justified; with few players, monthly maintenance; without active players, monthly review. Critical bugs take priority.
- iOS ARM64: V7.4 Public Beta; physical-device feedback and compatibility review, no promised new development schedule.
- Android ARM64: planned after iOS.

Mac 版按玩家活跃度调整更新频率：活跃时每周小更新、每月大更新（视实际需求）；用户较少时每月维护，无活跃用户时每月检查。严重问题优先处理。iOS V7.4 已进入实测反馈阶段，不承诺新的开发周期；Android 为后续计划。

[Report reproducible bugs / 反馈问题](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/issues/new?template=bug_report.md)

## 实机画面 · R3 gameplay

[**观看宣传片 · Watch the trailer on YouTube (1:16)**](https://www.youtube.com/watch?v=ac3Zfpd7y0g)

[![R3 trailer · Apple Silicon ARM64 and Metal](https://i.ytimg.com/vi/ac3Zfpd7y0g/maxresdefault.jpg)](https://www.youtube.com/watch?v=ac3Zfpd7y0g)

<a href="https://www.youtube.com/watch?v=ac3Zfpd7y0g&amp;t=19s"><img width="32%" alt="R3 video preview 1" src="https://i.ytimg.com/vi/ac3Zfpd7y0g/hq1.jpg"></a> <a href="https://www.youtube.com/watch?v=ac3Zfpd7y0g&amp;t=38s"><img width="32%" alt="R3 video preview 2" src="https://i.ytimg.com/vi/ac3Zfpd7y0g/hq2.jpg"></a> <a href="https://www.youtube.com/watch?v=ac3Zfpd7y0g&amp;t=57s"><img width="32%" alt="R3 video preview 3" src="https://i.ytimg.com/vi/ac3Zfpd7y0g/hq3.jpg"></a>

画面取自 R3 宣传片，点击小图可跳转至对应片段附近。当前 R5.0 的实际表现可能不同。  
These previews come from the earlier R3 video. R5.0 may perform differently.


## Previous releases / 历史版本

[R4.4 Alpha](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/tag/v0.2.2-alpha-r4.4) · [All releases](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases)

## Source and credits

The public tree contains selected patches, diagnostic tools and a [legacy R3 converter](converter/README.md). It cannot reproduce the full installer. See [release scope](docs/RELEASE-SCOPE.md) and [earlier R2 notes](docs/ALPHA-R2-PREVIEW.md).

Independent, noncommercial fan project. No affiliation with EA or Criterion. Thanks to the Zig and Python Build Standalone contributors.

## Development approach / 开发方式

Human project direction, acceptance criteria and release decisions, with AI-assisted coding, debugging, QA scripting and documentation. Reported results come from actual recorded tests; estimates and unverified device results are labeled separately. / 由项目负责人确定目标、验收标准与发行决定，AI 辅助实现、调试、测试脚本及文档；性能数据来自记录的实测，未验证设备与估计值单独标注。

## Architecture and upstream

- [ReXGlue SDK](https://github.com/rexglue/rexglue-sdk), revision `54dc932a01b044847f022810a6abbb9d4f8ca4d4`.
- [XeniOS](https://github.com/xenios-jp/XeniOS), revision `0761cac73829cbb7dc2b85ba4060fe01e6d4bb27`.
- [NFSMWiOS](https://github.com/ibuhs/NFSMWiOS), 2005 edition, bridge reference revision `bbb4d66aa5d2f85df39b0005cb65bf7d9bb01570`. Its bridge files are not redistributed in this snapshot. Thanks to its author and upstream contributors.
- [Xenia](https://github.com/xenia-project/xenia), upstream Xbox 360 emulator technology.

## License

The ReXGlue and XeniOS derived patches retain their respective upstream BSD-style license notices (see `licenses/`). Original standalone tools and project-authored patch contributions are offered under BSD-3-Clause (see `licenses/PROJECT-LICENSE`); upstream notices remain in force and no blanket license is asserted over other parties' works. See `docs/RELEASE-SCOPE.md`.
