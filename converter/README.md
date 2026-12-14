# Native Metal converter — source preview R2
This folder contains the project's Swift/AppKit interface and local conversion scripts, including simplified Chinese / English interface selection. It is a **source preview**, not a complete downloadable playable installer. The private R2 package has been validated on the project's test Mac, but the public package intentionally excludes the Metal bridge binary/source, SDK archive, toolchain binaries and game files.

Requirements for a future complete build: Apple Silicon, macOS 15+, Apple Command Line Tools, a compatible user-owned Xbox 360 ISO, and lawfully available matching ReXGlue 0.14.0 SDK and Metal driver. The bundled-path layout is described in convert.py; this snapshot does not provide the required runtime artifacts. Do not redistribute generated game code or binaries. No EA/Criterion affiliation or endorsement.

Local validation: 205/205 compile steps on one Mac, fresh directory and minimal PATH; direct Metal 1280x720 surface; game and converter signature checks. R2 changes the GUI only and keeps the same conversion backend. Second-Mac and full GUI workflow validation remain incomplete.

Licensing: project-authored source follows the repository's PROJECT-LICENSE; ReXGlue-derived templates retain the upstream BSD-style notice under ../licenses/. The NFSMWiOS bridge is excluded pending explicit redistribution permission; see issue #1.
