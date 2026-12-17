# NFSMW2012 Recomp · Apple Silicon

**[下载 R5.0 Mac Final / Download ZIP · 130.89 MB](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/download/v5.0.0/NFSMW2012-Installer-R5.0-Mac-Final.zip)** · [项目官网 / Website](https://hankaiyanh-dot.github.io/NFSMW2012-Recomp/) · [正式发行 / Release](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/tag/v5.0.0) · [安装与配置 / Setup](docs/R5.0-MAC-GUIDE.md) · [更新日志 / Changelog](docs/R5.0-MAC-CHANGELOG.md) · [反馈 / Issues](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/issues)

macOS 主开发阶段已结束，进入维护模式。请从 Releases 下载已发布的安装器，不要下载自动生成的 Source code。R5.0 Mac Final 是最后的功能版本名称，不代表所有稳定性项目通过。现有历史版本保留。

Active macOS feature development has ended. This project is now in maintenance mode. Download the published installer from Releases, not the auto-generated Source code ZIP. R5.0 Mac Final denotes the end of feature development, not a claim that all stability gates passed.

### 历史下载与说明 / Previous release

**[下载 R4.4 Alpha · Download ZIP · 117.39 MB](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/download/v0.2.2-alpha-r4.4/NFSMW2012-Installer-R4.4-Alpha.zip)**  |  [版本说明 · Release notes](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/tag/v0.2.2-alpha-r4.4)  |  [反馈问题 · Report a bug](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/issues/new?template=bug_report.md)

《极品飞车17：最高通缉》Xbox 360 版的非官方离线转换工具。请自备合法兼容的原版 ISO。安装包不含游戏。

An unofficial offline converter for the Xbox 360 edition of *Need for Speed: Most Wanted (2012)*. It uses static recompilation for native ARM64 execution and renders through Metal. Bring your own legally obtained, compatible disc image.

> [!WARNING]
> **Alpha** · 退出时可能卡死。请先备份存档，保存完成后再退出。  
> The game may hang on exit. Back up saves before testing and let saving finish before quitting.

## 安装指南 · Installation

| 项目 / Requirement | R4.4 Alpha |
| --- | --- |
| Mac | Apple Silicon · macOS 15+ 目标版本 / target |
| 空间 / Free space | 至少 5 GiB，另加 ISO / 5 GiB minimum, excluding the ISO |
| 默认设置 / Defaults | 窗口模式 · Windowed · 30 FPS |
| 实验选项 / Experimental | 60 FPS · MetalFX 720p → 1440p |
| 游戏语言 / Game languages | 繁體中文 · English |

### 中文

1. 下载并解压 **NFSMW2012-Installer-R4.4-Alpha.zip**。GitHub 自动生成的 Source code 压缩包无法代替安装器。
2. 打开解压后的安装器，选择兼容的 Xbox 360 原版 ISO。
3. 选择有足够空间的输出目录，开始本地转换。此版内置 Zig、Python 和运行时依赖。
4. 转换完成后，打开输出目录中生成的游戏 App。游玩时请保持 ISO 可访问，外置盘不要拔出。

### English

1. Extract **NFSMW2012-Installer-R4.4-Alpha.zip**. Choose the installer ZIP under Assets. GitHub’s source archives contain only the public source preview.
2. Open the installer and select your compatible original Xbox 360 ISO.
3. Choose an output folder with enough free space and start the offline conversion. R4.4 bundles Zig, Python and runtime dependencies.
4. Launch the generated app in the output folder. Keep the ISO accessible during play, including any external drive that holds it.

<details>
<summary>核对下载文件 · Verify SHA-256</summary>

在 ZIP 所在文件夹运行以下命令。若摘要不一致，请停止安装并重新下载。  
Run this in the download folder. If the digest differs, stop and download a fresh copy.

```sh
shasum -a 256 NFSMW2012-Installer-R4.4-Alpha.zip
```

Expected SHA-256 · 预期值

```text
f5d085a14c9496ea4ffa3a8557b744a221c87b893fc126ce918e61d3ffb95f43
```

</details>

## 实机画面 · R3 gameplay

[**观看宣传片 · Watch the trailer on YouTube (1:16)**](https://www.youtube.com/watch?v=ac3Zfpd7y0g)

[![R3 trailer · Apple Silicon ARM64 and Metal](https://i.ytimg.com/vi/ac3Zfpd7y0g/maxresdefault.jpg)](https://www.youtube.com/watch?v=ac3Zfpd7y0g)

<a href="https://www.youtube.com/watch?v=ac3Zfpd7y0g&amp;t=19s"><img width="32%" alt="R3 video preview 1" src="https://i.ytimg.com/vi/ac3Zfpd7y0g/hq1.jpg"></a> <a href="https://www.youtube.com/watch?v=ac3Zfpd7y0g&amp;t=38s"><img width="32%" alt="R3 video preview 2" src="https://i.ytimg.com/vi/ac3Zfpd7y0g/hq2.jpg"></a> <a href="https://www.youtube.com/watch?v=ac3Zfpd7y0g&amp;t=57s"><img width="32%" alt="R3 video preview 3" src="https://i.ytimg.com/vi/ac3Zfpd7y0g/hq3.jpg"></a>

画面取自 R3 宣传片，点击小图可跳转至对应片段附近。R4.4 更换了编译工具链，实际表现可能不同。  
These previews come from the earlier R3 video. R4.4 uses a different toolchain and may perform differently.

## 已知问题 · Testing status

仅在开发者的一台 Mac（macOS 27.2.1）上完成隔离转换测试。R4.4 已进入标题画面和城市车辆展示，仍有局部模型缺失、偶发卡顿和退出异常。完整赛事、存档重载及其他 Mac 的兼容性待验证。

The isolated conversion test ran on one Mac with macOS 27.2.1. R4.4 reached the title screen and city showcase. Missing geometry, stalls and exit hangs remain known issues. Full races, save reloads and other Macs still need testing.

[提交反馈 · Report a bug](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/issues/new?template=bug_report.md) · [已有问题 · Search issues](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/issues) · [R4.4 technical notes](docs/R4.4-PORTABLE-PREVIEW.md)

## Source and credits

The public tree contains selected patches, diagnostic tools and a [legacy R3 converter](converter/README.md). It cannot reproduce the full installer. See [release scope](docs/RELEASE-SCOPE.md) and [earlier R2 notes](docs/ALPHA-R2-PREVIEW.md).

Independent, noncommercial fan project. No affiliation with EA or Criterion. Thanks to the Zig and Python Build Standalone contributors.

## Architecture and upstream

- [ReXGlue SDK](https://github.com/rexglue/rexglue-sdk), revision `54dc932a01b044847f022810a6abbb9d4f8ca4d4`.
- [XeniOS](https://github.com/xenios-jp/XeniOS), revision `0761cac73829cbb7dc2b85ba4060fe01e6d4bb27`.
- [NFSMWiOS](https://github.com/ibuhs/NFSMWiOS), 2005 edition, bridge reference revision `bbb4d66aa5d2f85df39b0005cb65bf7d9bb01570`. Its bridge files are not redistributed in this snapshot. Thanks to its author and upstream contributors.
- [Xenia](https://github.com/xenia-project/xenia), upstream Xbox 360 emulator technology.

## License

The ReXGlue and XeniOS derived patches retain their respective upstream BSD-style license notices (see `licenses/`). Original standalone tools and project-authored patch contributions are offered under BSD-3-Clause (see `licenses/PROJECT-LICENSE`); upstream notices remain in force and no blanket license is asserted over other parties' works. See `docs/RELEASE-SCOPE.md`.
