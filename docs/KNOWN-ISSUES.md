# Known issues and patch limitations

- Metal's conservative synchronization remains enabled for both vertex and pixel memory exports. In one 3,001-frame world sample, GPU waits averaged 10.497 ms/frame (six waits per frame). Do not remove waits indiscriminately.
- A separate QA run recorded 23,240 recovered host page protection faults on six 16 KiB pages. 23,230/23,240 overlapped a declared vertex export range in a range-trace run. This is correlation, not proof of a race or exact write footprint.
- The Vulkan changed-word readback patch is an experimental workaround for stale CPU task data being overwritten. It may miss GPU writes that produce identical values. Preserve synchronization and review correctness before generalizing it.
- The Metal host-sync patch disables unavailable CPU read watch support, retaining conservative output synchronization. It is not a general memory-coherency fix.
- 2x internal rendering reached 2560x1440 output in isolation but failed scene transition or shutdown. Do not use as the stable configuration.
- 120 Hz virtual vblank did not unlock 60 FPS driving. Actual game timing and physics need investigation.
- Direct Metal complete race finish, frontend physical input, long-term stability, audio fidelity and full visual parity are not yet verified.
- Diagnostic patches are for analysis only. Reproduce on their pinned upstream bases and preserve unmodified copies. This repository is not a ready-to-build game.

# Release scope

This snapshot deliberately excludes the proprietary Xbox 360 game, original/generated executable sources, binary build artifacts, full raw logs and screenshots, saves, personal paths, credentials, and unreviewed third-party bridge code. The entire older private project history must not be made public as a shortcut. Create a fresh repository with only the reviewed release tree. A complete source-only build workflow and redistribution-rights audit are future tasks.
