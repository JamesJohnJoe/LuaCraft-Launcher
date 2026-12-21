# Platform builds

LuaCraft targets four platform families, each with its own runtime, native libraries, packaging, and validation.

- [Android](android/README.md): Android APK/AAB and ABI-specific native dependencies.
- [Windows](windows/README.md): Windows installer/portable build and DLL dependencies.
- [Linux](linux/README.md): AppImage/distribution packages and Linux shared libraries.
- [macOS](macos/README.md): app bundle/DMG, architecture-specific dylibs, signing and notarization.

GitHub Releases should contain distinct, clearly named assets for each OS and architecture, such as Windows x64, Linux x86_64, macOS Apple Silicon/Intel, and Android ABI-specific or universal APKs after full validation.

Do not assume that a library built for Android can be reused on desktop. Build and test each target independently. Release assets are not available yet.
