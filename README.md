# NFSMW2012 Recomp — source preview (v0.1.0-alpha)

Experimental static recompilation research for **Need for Speed: Most Wanted (2012), Xbox 360 edition**, targeting Apple Silicon macOS.

This is an unofficial, independent, source-only development snapshot, **not a downloadable game or a complete reproducible installer**. It does not include any proprietary game assets, original executables, generated game code, compiled game modules, or saves. No affiliation with or endorsement by Electronic Arts or Criterion is implied.

## Current private development milestones

| Area | Evidence |
| --- | --- |
| CPU | Native ARM64 ahead-of-time recompilation via ReXGlue |
| Graphics | Direct Metal backend adapted from XeniOS / the NFSMWiOS bridge; Vulkan fallback |
| Metal gameplay | Open-world driving and race entry/runtime verified, race finish not yet verified |
| Vulkan gameplay | Completed a race, saved and reloaded progress |
| Performance | Prior Apple Silicon test: about 30 FPS in world/races, 60 FPS in menus |
| Localization | Built-in Traditional Chinese text verified; no Simplified Chinese or Chinese voice claim |
| Resolution | 1x internal rendering stable enough for preview; 2x experiment not ready |

These are development observations, not guarantees for other hardware. The current public subset cannot launch the game by itself.

## Architecture and upstream

- [ReXGlue SDK](https://github.com/rexglue/rexglue-sdk), revision `54dc932a01b044847f022810a6abbb9d4f8ca4d4`.
- [XeniOS](https://github.com/xenios-jp/XeniOS), revision `0761cac73829cbb7dc2b85ba4060fe01e6d4bb27`.
- [NFSMWiOS](https://github.com/ibuhs/NFSMWiOS), 2005 edition, bridge reference revision `bbb4d66aa5d2f85df39b0005cb65bf7d9bb01570`. Its bridge files are not redistributed in this snapshot pending license review. Thanks to its author and upstream contributors.
- [Xenia](https://github.com/xenia-project/xenia), upstream Xbox 360 emulator technology.

## Included

- `patches/`: selected ReXGlue and XeniOS runtime changes and diagnostic patch; read the notes before applying.
- `tools/`: standalone read-only performance diagnostics and screenshot comparison source.
- `docs/`: known issues, upstream revisions, scope and licensing notes.
- `licenses/`: retained license notices from the relevant upstream trees.

The build still requires user-supplied, legally obtained game media and additional locally generated components. Reproduction from a clean checkout is **not yet validated**. Do not download or redistribute copyrighted game files.

## 中文说明

这是《极品飞车17：最高通缉》（2012，Xbox 360版）面向 Apple Silicon macOS 的静态重编译研究项目。当前公开内容仅为开发预览源码，含部分运行时补丁、诊断工具与技术说明。私有开发版已实现 ARM64 原生运行、直接 Metal 渲染、开放世界驾驶与繁体中文界面；Metal 完整赛事结算、60FPS驾驶、2K/4K内部渲染和图形正确性仍待完善。Vulkan 回退版已验证整场赛事和存档恢复。

不附带游戏本体、镜像、原游戏程序或由原程序生成的代码。请勿将本项目视作正式发行的游戏或开箱即用的安装包。

## License

The ReXGlue and XeniOS derived patches retain their respective upstream BSD-style license notices (see `licenses/`). Original standalone tools and project-authored patch contributions are offered under BSD-3-Clause (see `licenses/PROJECT-LICENSE`); upstream notices remain in force and no blanket license is asserted over other parties' works. See `docs/RELEASE-SCOPE.md`.
