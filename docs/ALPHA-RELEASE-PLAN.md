# macOS v0.1.0-alpha release preparation

Status: plan, not a shipped playable release. The public source preview is deliberately incomplete. Do not advertise a ready-to-play download until the gates below are satisfied.

## Scope

Apple Silicon macOS only. Native ARM64 AOT, direct Metal as primary backend, Vulkan fallback if independently verified and distributable. Keep 1x internal resolution for the first release. Stable 30 FPS driving is a target, not a guarantee. Android, iOS, Windows builder, 60 FPS driving, 2x internal resolution and 1.6 GB compression are deferred.

## Evidence already available

Private development observations: Metal entered open-world driving and races; full race finish is not verified. Vulkan completed a race, saved and reloaded. Prior world/race samples were about 30 FPS, menus about 60 FPS. Traditional Chinese text was observed. See README and KNOWN-ISSUES. These are not acceptance results for a clean public build.

## Ordered release gates

| ID | Task | Required evidence |
| --- | --- | --- |
| R0 | Freeze working baseline | Record exact source revisions, build flags, binary hashes, configs and separate save profiles; preserve existing working Vulkan and Metal builds. |
| R1 | Provenance audit | Verify license for every distributed file, especially the NFSMWiOS-derived bridge. Exclude unclear code or replace it with independently implementable, reviewed upstream components. Retain notices. No private repository history. |
| R2 | Reproducible local generation | On a fresh checkout, accept user-owned compatible Xbox 360 game media, generate required code locally, build ARM64 and assemble App. No private absolute paths or pre-generated guest binaries in download. |
| R3 | Safe user workflow | Friendly preflight, media validation, build progress/log, failure recovery, separate save directory, offline operation once dependencies are present. No admin requirement for normal play; document any actual prerequisite. |
| R4 | Gameplay smoke test | On a locally generated App: title, controls, open world, a complete race, reward/unlock, save, quit and reload. Verify Metal and fallback separately; record failures honestly. |
| R5 | Stability and compatibility | At least 30 minutes of uninterrupted gameplay, scene transitions, audio, input and memory monitoring; record OS and chip, FPS distribution and known defects. Prefer a second Apple Silicon tester; disclose if only one device tested. |
| R6 | Distribution hygiene | Stage only individually reviewed redistributable files, check exact allowlist and SHA256 using tools/verify-source-stage.py, inspect archives manually, check notices, scan for secrets and private paths. No ISO, XEX, assets, generated guest code or game executable. |
| R7 | Release | Review notes against evidence. Publish a GitHub prerelease with checksums, dependency instructions, limitations and issue link. Verify each download after publication. |

Do not mark a gate complete without evidence. A Metal race failure does not invalidate the separately verified Vulkan fallback, but must be visible in the release notes. If a game cannot be generated from the public package plus user-owned data, release it only as a source preview.

## Maintenance

Keep runtime changes and resource conversion changes separate. Do not merge experimental sync removal, scaled rendering or timing changes into the baseline merely for FPS. Do not overwrite original media or existing saves. No paid service required or enabled by this plan.

Use the existing project and a dedicated release-prep branch. Merge only reviewed changes. Never publish the older private repository wholesale.
