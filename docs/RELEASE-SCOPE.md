# Release review

This page describes the public source preview, not the separate release assets. This tree does not reproduce the R5.0 Mac Final installer either. The [R5.0 Mac Final installer](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/tag/v5.0.0) is the current release. The [R4.4 Alpha installer](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/tag/v0.2.2-alpha-r4.4) is a separate download. The source preview alone cannot reproduce that ZIP.

Included in this snapshot:
- ReXGlue runtime patches under the upstream notice.
- XeniOS runtime patch under the upstream notice.
- Standalone local diagnostics and source code written for this project.
- Technical descriptions and exact public upstream revisions.

Excluded:
- Disc, XEX, generated guest C++, translated binaries, assets, caches, save data, game screenshots, and all old repository history.
- NFSMWiOS bridge sources and derived files.
- Build scripts that assume private absolute paths or require unavailable artifacts.
- Proprietary Apple toolchains and bundled third-party binaries.

Upstream license notices are retained without changing their attribution. Project-authored standalone tools and patch contributions are offered under BSD-3-Clause, alongside preserved upstream notices. No claim of permission to distribute EA's game or derivative executable code.

## iOS V7.4 Public Beta

The [iOS beta release](https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/tag/v7.4.0-beta) provides two unsigned IPA builds and separate open-source notices and relink materials. The public tree is not a complete reproducible iOS build. See the release notes for the scope of the LGPL materials and isolated relink validation; physical-device signing and installation remain unverified. The original game ISO and assets are not included.
