# Runtime dependency manager

Inspired by the separation of runtime assets observed in the supplied FCL APK. This directory stores LuaCraft runtime manifests and integration code, not copied FCL binaries.

Planned subdirectories:

- java/: redistributable JVM packages and runtime manifests, selected by Java major version and platform architecture.
- lwjgl/: LWJGL Java modules and native modules selected as a compatible set.
- jna/: JNA metadata and native dispatch dependencies where required.
- native/: runtime-native libraries grouped by operating system and architecture/ABI.
- launchers/: small, versioned launch helpers or adapters with source and license information.

## Rules

- Never mix game version selection with JVM version selection.
- Resolve Java major version requirements from the selected Minecraft version and loader.
- Resolve native libraries by operating system and architecture/ABI, not just by CPU name.
- Do not place Android shared objects in desktop runtime folders or vice versa.
- Do not commit third-party binary payloads until licenses and redistribution permissions are verified.
- Record version, upstream source, checksum, license, target platforms, and supported architectures for every downloaded runtime component.

No JVM or LWJGL payloads are bundled in this repository yet.
