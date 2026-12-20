# Platform builds

LuaCraft targets four platform families, but each requires its own packaging and runtime validation.

| Platform | Planned release artifact | Notes |
|---|---|---|
| Windows | Installer and/or portable archive | JVM discovery, process launching, file permissions, code signing |
| macOS | App bundle / DMG | Architecture-specific builds, signing and notarization |
| Linux | AppImage and/or distribution packages | JVM discovery, native libraries, desktop integration |
| Android | APK / AAB | Scoped storage, supported JVM/runtime strategy, app sandbox and device testing |

## Release repository layout (planned)

GitHub Releases should contain distinct assets, for example:

- `LuaCraft-Windows-x64-<version>.zip`
- `LuaCraft-macOS-arm64-<version>.dmg`
- `LuaCraft-Linux-x86_64-<version>.AppImage`
- `LuaCraft-Android-universal-<version>.apk`

These are naming examples, not existing downloads.

## CI plan

Use separate build jobs for Windows, macOS, Linux, and Android. Each job should publish only after tests pass. Release artifacts should include SHA-256 checksums, a changelog, supported architecture, supported game/runtime features, and known limitations.

Do not bundle Minecraft game files, proprietary Microsoft assets, or unlicensed JVM distributions. Select redistributable runtime components and comply with their licenses.
