# Architecture

## 3D Lua launcher layer

The recommended interface prototype lives in `defold/` and uses Defold: a Lua-scripted engine with native 3D models, cameras, GUI overlays, and platform build tooling. The old `launcher/` LÖVE project is retained as an earlier 2D interface experiment.

The 3D layer is for the launcher experience: block-built avatar, showcase environment, orbit camera, and UI. It does not replace Minecraft's Java or Bedrock runtime.

## High-level design

```text
Defold 3D Lua launcher UI
        |
        +-- Java profile manager ---- Java version / loader adapters
        |                                  |
        |                                  +-- JVM process launcher
        |                                         |
        |                                         +-- Minecraft Java + Java mods
        |
        +-- Bedrock profile manager -- Bedrock package / manifest adapters
        |                                  |
        |                                  +-- Official platform launch handoff
        |                                      (where supported)
        |
        +-- Shader and performance settings
        +-- Language and theme manager
        +-- Optional conversion tools (opt-in, partial)
        +-- Platform services (files, downloads, process, secure storage)
```

## Separation is mandatory

Java and Bedrock have independent profile stores and content roots. A Java profile may contain a Java game version, JVM selection, loader, mods, resource packs, shader settings, and launch arguments. A Bedrock profile may contain a Bedrock version reference, worlds, resource packs, behavior packs, and add-on dependency information. Never point one edition's installer or content scanner at the other edition's directories by default.

## Java runtime boundary

Java Edition and Java mods require a compatible JVM and Minecraft's Java runtime environment. The launcher must:

1. Resolve a selected Minecraft version using authoritative version metadata.
2. Resolve libraries, assets, native libraries, and Java runtime requirements.
3. Install the chosen loader using its documented installer/metadata format.
4. Inspect mod archives safely and read supported metadata such as Fabric `fabric.mod.json`, Forge/NeoForge `META-INF/mods.toml`, and Quilt metadata when present.
5. Build a dependency/conflict report before launch.
6. Start the correct JVM process and capture logs.

The current 3D prototype does none of these steps yet. Each must be implemented and tested separately.

## Bedrock boundary

Bedrock add-ons are package and manifest based. The planned importer recognizes `.mcaddon`, `.mcpack`, and `.mcworld` extensions, then validates package manifests and UUID/dependency relationships. Actual installation and launch handoff must follow each platform's supported application and filesystem permissions.

## Optional conversion

Conversion is disabled by default. A conversion job should:
- operate on a copy;
- identify each asset and feature;
- convert only known compatible formats;
- list every skipped or approximated feature;
- never claim scripts or game mechanics were converted unless the target API supports them.

## Marketplace and account security

The Marketplace panel is an integration point, not a substitute store. Use official authentication and supported entitlement/download flows. Do not collect Microsoft passwords, scrape private endpoints, remove DRM, or redistribute purchased content. Store tokens only in OS secure storage and never log them.

## Platform adapters

Use platform-specific adapters for file locations, process spawning, notifications, secure storage, JVM availability, and packaging. Android, Windows, macOS, and Linux differ substantially; a shared Lua UI does not make all native capabilities identical.

## Official engine references

- Defold: https://defold.com/
- Lua scripting: https://defold.com/manuals/lua/
- 3D models: https://defold.com/manuals/model/
- Cameras: https://defold.com/manuals/camera/
- GUI: https://defold.com/manuals/gui/
