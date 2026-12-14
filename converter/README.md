# NFSMW2012 Converter R3 — public standalone installer

**[Download the R3 installer](https://raw.githubusercontent.com/hankaiyanh-dot/NFSMW2012-Recomp/main/converter/releases/Install-NFSMW2012-R3.command)** (right-click / Save Link As). This is the bilingual native ARM64 conversion tool itself; it does not contain any game files, Metal driver, SDK or toolchain binary.

## Requirements
- Apple Silicon Mac, macOS 15 or newer (locally tested on one Mac).
- Apple Command Line Tools (`xcode-select --install`), CMake and Ninja (e.g. `brew install cmake ninja` if using Homebrew).
- Your own lawfully obtained compatible Xbox 360 ISO.
- Official [ReXGlue SDK 0.14.0 mac-arm64 ZIP](https://github.com/rexglue/rexglue-sdk/releases/download/v0.14.0/rexglue-sdk-0.14.0-mac-arm64.zip).
- A lawfully obtained matching `librexgpu-xenos-metal.dylib`. The required SHA-256 is `c99920b9d8f04c3c371b3e5cf5a1de131d4dc26c0aee1897f60509b336e9057b`. **No public download of this driver is provided; without it the conversion cannot finish.** See [issue #1](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/issues/1).

## Install
Save the .command file in Downloads, then in Terminal run:
```sh
/bin/bash ~/Downloads/Install-NFSMW2012-R3.command
```
The installer verifies the embedded ZIP SHA-256, extracts a locally ad-hoc-signed AppKit app into a new folder under Downloads, and verifies its signature. Open that app, select the ISO, driver, SDK ZIP and output directory, select game language, then Convert. It does not disable Gatekeeper. Not notarized. Alternatively build from source using `bash converter/build-public.sh` from the repository root.

## 中文
公开版 R3 转换器支持简体中文与英文界面。请自行准备合法原版 ISO、匹配 Metal 驱动、官方 SDK ZIP，以及 Apple Command Line Tools、CMake、Ninja。本工具不附带游戏、驱动或 SDK；缺少匹配驱动时不能完成转换。原私有版完整构建已在一台 Mac 测试通过，R3 的独立依赖预检、签名与打包已验证；尚未完成第二台 Mac 或 R3 完整图形操作验收。非 EA 官方项目。

ZIP payload SHA-256: `362b2f48021ed71923af8fda7afcee86d2c35e914854201333571b8346f6a68b`.

The project-authored source and applicable upstream notices are included. The third-party NFSMWiOS bridge and original game files are excluded. Do not distribute generated game code or binaries.
