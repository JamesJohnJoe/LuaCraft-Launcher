# Architecture

## 3D Lua launcher layer

The recommended interface prototype lives in defold/ and uses Defold: a Lua-scripted engine with native 3D models, cameras, GUI overlays, and platform build tooling. The old launcher/ LÖVE project is retained as an earlier 2D interface experiment.

The 3D layer is for the launcher experience: block-built avatar, showcase environment, orbit camera, and UI. It does not replace Minecraft's Java or Bedrock runtime.

## FCL-inspired subsystem layout

The supplied FCL APK separates Java runtimes, LWJGL/JNA libraries, game-version data, mod/modpack indexes, controller mappings, graphics backends, and Android ABI-specific native libraries. LuaCraft applies the same organizational principle with additional desktop and Bedrock subsystems.

    Defold 3D Lua UI
       |
       +-- Launcher services
       |     +-- download/update manager
       |     +-- account and secure-storage adapter
       |     +-- input/controller manager
       |     +-- localization and theme manager
       |
       +-- Java Edition
       |     +-- Java version catalogue
       |     +-- isolated Java profiles
       |     +-- JVM runtime manager
       |     +-- LWJGL/JNA/native dependency resolver
       |     +-- loader and mod metadata adapters
       |     +-- JVM process launcher
       |
       +-- Bedrock Edition
       |     +-- separate Bedrock version catalogue
       |     +-- isolated Bedrock profiles
       |     +-- world and add-on importer
       |     +-- official Marketplace entry point
       |
       +-- Shared launcher utilities
             +-- graphics capability discovery
             +-- edition-specific shader adapters
             +-- diagnostics and logs
             +-- platform packaging/release services

## Strict edition separation

Java and Bedrock have independent profile stores and content roots. A Java profile may contain a Java game version, JVM selection, loader, mods, resource packs, shader settings, and launch arguments. A Bedrock profile may contain a Bedrock version reference, worlds, resource packs, behavior packs, and add-on dependency information. Never point one edition's installer or content scanner at the other edition's directories by default.

## Java runtime and version management

Keep these components separate:

1. Java game version metadata and display aliases.
2. JVM major version and platform-specific runtime payload.
3. LWJGL/JNA and their compatible native libraries.
4. Minecraft libraries, assets, and client files.
5. Loader-specific files and installer adapters.
6. Per-profile mods, resource packs, saves, config, logs, and shader packs.

Resolve the selected game version using authoritative metadata. Resolve its required Java version. Select compatible libraries and native files by OS and architecture/ABI. Install a loader using its documented installer/metadata format. Inspect mod archives safely and read supported metadata such as Fabric fabric.mod.json, Forge/NeoForge META-INF/mods.toml, and Quilt metadata when present. Build dependency/conflict reports before starting the JVM.

## Bedrock runtime and content management

Bedrock add-ons are package and manifest based. The planned importer recognizes .mcaddon, .mcpack, and .mcworld, then validates package contents, manifests, UUIDs, and dependency relationships. Actual installation and launch handoff must follow each platform's supported application and filesystem permissions.

Bedrock version metadata, profiles, worlds, resource packs, and behavior packs remain independent from Java data. Marketplace access uses official supported authentication and entitlement flows; LuaCraft does not bypass DRM or repackage purchased content.

## Graphics and performance

Use renderer adapters and device capability checks. The FCL APK reference contains multiple Android graphics/native components (including EGL/GLES, ANGLE, Mesa, GL4ES, and Vulkan-related libraries); this is a reason to isolate renderer integrations, not to copy those libraries.

Java shader packs and Bedrock graphics packs are different formats. Only offer settings supported by the active renderer and edition. Performance presets must be benchmarked; do not promise a fixed FPS improvement.

## Optional Java/Bedrock conversion

Conversion is disabled by default. A conversion job must:
- operate on a copy;
- identify each asset and feature;
- convert only known compatible formats;
- list skipped or approximated features;
- never claim game scripts or mechanics were converted unless the target API supports them.

## Platform adapters

Use platform-specific adapters for file locations, process spawning, notifications, secure storage, JVM availability, graphics, and packaging. Android, Windows, macOS, and Linux differ substantially; a shared Lua UI does not make all native capabilities identical.

See [FCL APK Structure Reference](FCL-APK-STRUCTURE-REFERENCE.md), [runtime/](../runtime/README.md), [catalogs/](../catalogs/README.md), [profiles/](../profiles/java/README.md), and [platforms/](../platforms/README.md).
