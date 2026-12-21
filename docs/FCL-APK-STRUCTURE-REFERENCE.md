# FCL APK structure reference

**Reference artifact supplied in this conversation:** FCL-release-1.3.5.3-all.apk.

This records the high-level structure observed in that APK and how LuaCraft will adapt the organization. It is an architectural reference only. LuaCraft does not copy FCL application code, bundled libraries, assets, or proprietary implementation.

## What was observed

| APK area | Observed contents | LuaCraft design lesson |
|---|---|---|
| assets/app_runtime/java/ | Bundled JRE payloads for Java 8, 17, 21, and 25, with architecture-specific and universal archives | Keep Java runtime manifests and installations in a dedicated runtime manager, separate from game versions |
| assets/app_runtime/lwjgl/ | LWJGL 3.3.3 JARs and native libraries | Treat graphics/window/audio/input libraries as a versioned runtime dependency set |
| assets/app_runtime/jna/ | Multiple JNA version directories and native dispatch libraries | Version native bridge dependencies explicitly |
| assets/game/ | Game-side wrapper/patcher JARs, version list, aliases, and unlisted-version metadata | Separate authoritative version catalogue, display aliases, compatibility metadata, and launch helpers |
| assets/addon/ | Mod and modpack CSV catalogues | Keep mod discovery and modpack indexes separate from the game-version index |
| assets/controllers/ | Controller mapping JSON | Give controller profiles their own catalogue and persistence |
| assets/options.txt | Default game graphics/control options | Store defaults as templates; keep user settings in each profile |
| lib/<abi>/ | Native libraries for arm64-v8a, armeabi-v7a, x86, and x86_64 | Resolve native libraries by operating system, CPU architecture, and ABI |
| graphics libraries under lib/ | EGL/GLES, Mesa, ANGLE, GL4ES, Vulkan-related and other renderer/native support libraries | Use renderer adapters rather than assuming a single graphics backend |

The APK also contains Android resources, DEX files, legal notices, and third-party license texts. Those are normal Android application packaging elements, not a reusable launcher source tree.

## LuaCraft's adapted structure

LuaCraft will keep these subsystems separate:

- **Launcher UI:** Defold 3D Lua front-end and UI state.
- **Game catalogues:** Java version metadata and Bedrock version metadata are independent.
- **Java runtime:** JVM distributions, LWJGL versions, Java-side libraries, natives, and loader installers.
- **Java game data:** Versions, assets, libraries, logs, saves, mods, resource packs, and shader packs.
- **Mod catalogues:** Mod and modpack discovery metadata kept separate from installed mod files.
- **Bedrock data:** Bedrock version profiles, worlds, resource packs, behavior packs, add-ons, and Marketplace entry point.
- **Graphics:** Renderer selection, GPU capability checks, shader packs, and performance presets.
- **Input:** Controller profiles and key/mouse/touch mappings.
- **Platform packaging:** Separate Android, Windows, Linux, and macOS build/release jobs.

## Important differences from FCL

FCL is an Android launcher package. LuaCraft has a wider target: Android, Windows, Linux, and macOS, and its design also includes a separate Bedrock management area. The APK's Java runtime and native library layout is useful inspiration for the Java-on-Android part, but it cannot be copied as a complete cross-platform layout.

The supplied APK includes Android ABI libraries. Those binaries are not interchangeable with Windows DLLs, macOS dylibs, or Linux shared libraries. LuaCraft must build or obtain compatible dependencies for each target platform and architecture.

The APK contains Java-side runtime assets and native libraries; it does not establish that Minecraft itself has been rewritten in Lua. LuaCraft's Lua layer manages the launcher, while a JVM is still needed to execute Java Edition and Java mods.

## Licensing and distribution

Do not extract and commit FCL bundled binaries, JARs, native libraries, resources, or application code into LuaCraft. Do not bundle Minecraft game files or paid Marketplace content. Each dependency must be sourced independently, checked for redistribution rights, pinned by version, and accompanied by required license notices. Runtime downloads must use a supported distribution source and verify checksums/signatures where available.

## Next implementation order

1. Implement isolated Java and Bedrock profile roots and data models.
2. Implement Java version catalogue and version installation pipeline.
3. Implement JVM discovery/provisioning and platform/ABI-specific native dependency resolver.
4. Implement Java loader installation and JAR metadata/dependency scanner.
5. Implement Bedrock package manifest validation and pack/world import.
6. Add renderer capability discovery, shader profiles, and controller mapping.
7. Add platform-specific build/release workflows.
