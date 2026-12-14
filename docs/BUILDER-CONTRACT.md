# Alpha builder contract (implementation specification)

This document describes the proposed macOS builder; it is not an implemented or tested build pipeline.

## Input and output

Input: a compatible, legally obtained Xbox 360 copy of Need for Speed: Most Wanted (2012). Confirm exact supported media/region/update by reading title metadata from the known working local baseline. Do not assume compatibility from filename or ISO size. Record verified media identifiers and hashes where appropriate, without distributing the media.

Output: a locally generated ARM64 macOS App, with the necessary user-generated components and resources. No upload of input media, generated code, or game binaries. The publicly distributed builder contains only audited tools, patches, instructions and redistributable components.

## Pipeline

1. Preflight: check macOS/ARM64, toolchain and SDK availability, source/destination permissions, compatible media and free disk space. Show real estimates from inputs, including peak temporary storage.
2. Prepare: create a unique working directory; extract only required files from user-owned media; preserve the original input read-only. Pin upstream dependencies to audited revisions and verify downloads when hashes are available.
3. Generate: use the existing proven static recompilation configuration. Generate guest code locally; retain provenance and logs. Do not guess title addresses or missing patches.
4. Build: use the verified runtime and direct Metal backend; retain Vulkan as a separate fallback if verified. Use release flags validated on the baseline. Check target architecture, linked libraries and runtime assets.
5. Assemble: create a self-contained local App using the proven launcher and relative paths. Apply appropriate local signing only as needed and explain Gatekeeper behavior. Do not require bypassing system-wide security settings. Separate persistent saves from the App.
6. Validate: check expected files and hashes, run actual launch/gameplay tests on macOS. Show failures as failures, not successful builds.
7. Export: write to an explicit user-selected destination, fail rather than silently overwrite, and retain logs. Clean only owned temporary outputs after success or explicit confirmation.

## Interface

A simple GUI: select game media, choose output directory and backend, run preflight, then Build. Provide cancel, progress, readable logs, reveal output and retry. A command-line equivalent should support automation and return nonzero for failures.

Build phase contracts: each phase records status, input fingerprints, outputs and elapsed time. Resume only if fingerprints match. All paths are local and user selected. Use argv arrays for subprocesses, not interpolated shell strings.

## Reuse and deferred features

Reuse the existing macOS launcher, verified runtime config and current working builds rather than inventing replacement code. Reuse a shared extraction and resource module for eventual Android/iOS/Windows-host support, but do not implement those targets in alpha.

Unknowns requiring Mac inspection: exact game media compatibility, complete runtime patch inventory, bridge licensing, clean build time, disk usage, builder size and toolchain dependencies. No 1.6 GB target is enforced for alpha.
