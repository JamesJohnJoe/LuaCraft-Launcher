# Java Edition subsystem

This directory is reserved for Java Edition-specific profile, version, JVM, loader, mod, resource-pack, and shader integrations.

## Planned responsibilities

- Separate Java version profiles and game directories.
- Resolve Minecraft version manifests and required libraries.
- Discover or provision an appropriate JVM.
- Install and configure Vanilla, Forge, Fabric, NeoForge, and Quilt.
- Add legacy loader adapters after the current loaders are stable.
- Inspect JAR archives and parse known metadata formats.
- Check dependencies, required Minecraft versions, loader versions, duplicate IDs, and conflicts.
- Launch through the JVM with platform-aware arguments and diagnostics.

## Important

A `.jar` extension alone does not prove a file is a valid mod. The scanner must inspect archive contents and supported metadata safely. Lua manages the workflow; a JVM executes the game and Java mod bytecode. No Java game-launch implementation exists yet in this repository.
