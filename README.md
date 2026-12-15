# NFSMW2012 Recomp — source preview (v0.1.0-alpha)

Experimental static recompilation research for **Need for Speed: Most Wanted (2012), Xbox 360 edition**, targeting Apple Silicon macOS.

This is an unofficial, independent, source-only development snapshot, **not a downloadable game or a complete reproducible installer**. It does not include any proprietary game assets, original executables, generated game code, compiled game modules, or saves. No affiliation with or endorsement by Electronic Arts or Criterion is implied.

## December 15, 2026 — R4.4 offline conversion research update

The [R4.4 source-only research update](docs/R4.4-PORTABLE-PREVIEW.md) and [guest-code section validator](tools/guest_section.py) are now available. A private 117.39 MB installer completed local ISO conversion in a sandbox without network or access to Apple CLT, but a linker regression prevents verified clean shutdown. **The full portable installer is not released.** Prior private 60 FPS controlled driving and memory improvements are documented in the update; gameplay parity of the new compiler output remains unverified.

## Current private development milestones

| Area | Evidence |
| --- | --- |
| CPU | Native ARM64 ahead-of-time recompilation via ReXGlue |
| Graphics | Direct Metal backend adapted from XeniOS / the NFSMWiOS bridge (native Metal is the release target) |
| Metal gameplay | Open-world driving, race completion and results screen verified on the private build; locally regenerated app tested by project owner |
| Vulkan gameplay | Completed a race, saved and reloaded progress |
| Performance | Prior Apple Silicon test: about 30 FPS in world/races, 60 FPS in menus |
| Localization | Built-in Traditional Chinese text verified; no Simplified Chinese or Chinese voice claim |
| Resolution | 1x internal rendering stable enough for preview; 2x experiment not ready |

These are development observations, not guarantees for other hardware. The current public subset cannot launch the game by itself.

## Release status — December 14, 2026

**The public repository remains a source preview, not an official downloadable playable release.** The [public R3 bilingual converter installer](converter/README.md) is now available. It imports user-supplied compatible ISO, official SDK and matching Metal driver, which is not included. The complete private converter R2 passed local validation. It accepts a compatible original Xbox 360 ISO and builds a native ARM64 app with direct Metal rendering. Apple Command Line Tools are required. The game and ISO are not included.

- Clean-directory build: 205/205 tasks completed; game bundle signature verified before and after launch.
- Runtime observed: 1280×720 Metal surface, 55,713 registered functions, 6,336 command buffers during the bounded fresh-start test.
- Actual gameplay footage includes a race results screen. 1440p60 refers to video capture/export, not guaranteed game performance.
- The public binary distribution is pending explicit permission for the NFSMWiOS bridge and final distribution review. No bundled playable download is currently offered; R3 is a standalone converter requiring the matching driver.

## Architecture and upstream

- [ReXGlue SDK](https://github.com/rexglue/rexglue-sdk), revision `54dc932a01b044847f022810a6abbb9d4f8ca4d4`.
- [XeniOS](https://github.com/xenios-jp/XeniOS), revision `0761cac73829cbb7dc2b85ba4060fe01e6d4bb27`.
- [NFSMWiOS](https://github.com/ibuhs/NFSMWiOS), 2005 edition, bridge reference revision `bbb4d66aa5d2f85df39b0005cb65bf7d9bb01570`. Its bridge files are not redistributed in this snapshot pending license review. Thanks to its author and upstream contributors.
- [Xenia](https://github.com/xenia-project/xenia), upstream Xbox 360 emulator technology.

## Included

- [**Download R3 converter installer**](https://raw.githubusercontent.com/hankaiyanh-dot/NFSMW2012-Recomp/main/converter/releases/Install-NFSMW2012-R3.command) — see [requirements and instructions](converter/README.md).

- [`converter/`](converter/README.md): bilingual native AppKit interface, ISO preflight, local build scripts and build templates (source preview; required runtime artifacts excluded).
- [`docs/ALPHA-R2-PREVIEW.md`](docs/ALPHA-R2-PREVIEW.md): R2 preview and validation notes.
- `patches/`: selected ReXGlue and XeniOS runtime changes and diagnostic patch; read the notes before applying.
- `tools/`: standalone read-only performance diagnostics and screenshot comparison source.
- `docs/`: known issues, upstream revisions, scope and licensing notes.
- `licenses/`: retained license notices from the relevant upstream trees.

The build still requires user-supplied, legally obtained game media and additional locally generated components. A private, standalone native AppKit converter has successfully generated an ARM64 game bundle from a matching user-supplied ISO in a fresh directory with a clean HOME and minimal PATH. This was tested on one Mac, not a second machine or a clean operating system. The complete converter is **not yet available publicly**. Do not download or redistribute copyrighted game files.

## 中文说明

这是《极品飞车17：最高通缉》（2012，Xbox 360版）面向 Apple Silicon macOS 的静态重编译研究项目。当前公开内容仅为开发预览源码，含部分运行时补丁、诊断工具与技术说明。私有开发版已实现 ARM64 原生运行、直接 Metal 渲染、开放世界驾驶与繁体中文界面；Metal 实机赛事及结算已录制，独立转换器也已在全新路径完成构建、启动测试，项目作者已确认新生成游戏的实际游玩体验无明显问题。60FPS驾驶、2K/4K内部渲染和不同 Mac 的兼容性不作保证。Vulkan 回退版已验证整场赛事和存档恢复。

不附带游戏本体、镜像、原游戏程序或由原程序生成的代码。请勿将本项目视作正式发行的游戏或开箱即用的安装包。

## License

The ReXGlue and XeniOS derived patches retain their respective upstream BSD-style license notices (see `licenses/`). Original standalone tools and project-authored patch contributions are offered under BSD-3-Clause (see `licenses/PROJECT-LICENSE`); upstream notices remain in force and no blanket license is asserted over other parties' works. See `docs/RELEASE-SCOPE.md`.
