# NFSMW2012 Recomp v0.1.0-alpha — DRAFT, not for publication yet

Unofficial experimental Xbox 360 static recompilation research targeting Apple Silicon macOS. Not affiliated with or endorsed by Electronic Arts or Criterion.

## What the release will contain

A reviewed source/build-tool package and instructions for generating a local macOS App from a compatible, lawfully obtained copy of the game. No original game media, assets, generated game code or compiled game executable is distributed.

## Current status

Development baseline: ARM64 AOT, direct Metal open-world driving, Vulkan fallback with a completed race and save reload. Prior tests reported approximately 30 FPS in driving and 60 FPS in menus. Built-in Traditional Chinese text was observed. These results are limited to private development tests.

The current public source preview is not independently buildable. Replace this paragraph with actual clean-checkout test results only after release gates pass.

## Required before publishing a playable prerelease

- Supported macOS versions/chips, media identifiers, toolchain versions and tested build instructions: TBD.
- Actual tested backends, controls, completed race/save results, known rendering/audio defects: TBD.
- Tested build time, download size, installed/peak storage, FPS and stability conditions: TBD.
- Audited upstream notices and builder download SHA256: TBD.

## Support

Report the chip, macOS version, backend, stage, reproducible steps and sanitized logs in GitHub Issues. Do not upload game data, personal paths or credentials.

A 60 FPS driving mode, 2x rendering, mobile ports and Windows-hosted builder are not included in the initial release scope.

If clean generation is not validated, use the title "Source preview" instead of claiming this is a playable release.
