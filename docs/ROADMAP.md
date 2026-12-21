# Roadmap

This roadmap distinguishes planned work from working features.

## Phase 0 — Repository and UI prototype
- [x] Create public repository and initial structure.
- [x] Add a legacy LÖVE-based Lua 2D UI prototype.
- [x] Add a Defold 3D Lua showcase with block avatar, orbit camera, and Java/Bedrock HUD (visual prototype only).
- [x] Show Java and Bedrock as separate sections.
- [x] Add starter language and theme selection.
- [ ] Add automated Lua syntax, Defold build, and UI interaction tests.

## Phase 1 — Reliable launcher foundations
- [ ] Persistent, isolated Java and Bedrock profile stores.
- [ ] Platform-specific data directories and safe file operations.
- [ ] Download manager with resumable downloads, checksums, and cancellation.
- [ ] Official game-version manifest readers and cache.
- [ ] Structured logs, diagnostics, and crash reports with secret redaction.

## Phase 2 — Java Edition
- [ ] JVM discovery and runtime provisioning using redistributable runtimes.
- [ ] Minecraft version installation and launch on desktop platforms.
- [ ] Forge, Fabric, NeoForge, and Quilt adapters.
- [ ] Legacy loader adapters where technically and legally feasible.
- [ ] JAR archive inspection, metadata parsing, dependency and conflict checks.
- [ ] Per-profile mods, resource packs, shader packs, and Java arguments.
- [ ] Android Java runtime research and a dedicated compatibility milestone.

## Phase 3 — Bedrock Edition
- [ ] Separate Bedrock version/profile catalogue.
- [ ] Validate `.mcaddon`, `.mcpack`, and `.mcworld` packages.
- [ ] Parse pack manifests, UUIDs, and dependencies.
- [ ] Install/import packs through supported platform mechanisms.
- [ ] Import and back up worlds.
- [ ] Official Marketplace entry point subject to platform support, sign-in, ownership, and DRM.

## Phase 4 — Visuals and performance
- [ ] Shader preset catalogue per renderer and edition.
- [ ] User shader-pack import and compatibility warnings.
- [ ] Renderer-specific advanced settings.
- [ ] Performance presets for low, balanced, and high-end devices.
- [ ] Benchmark-based recommendations rather than guaranteed FPS claims.

## Phase 5 — Languages and conversion
- [ ] Full launcher localization and in-game language handoff where supported.
- [ ] Community language packs and playful easter-egg translations.
- [ ] Opt-in asset conversion pipeline with backups and detailed reports.
- [ ] Tests for conversion fidelity and unsupported feature detection.

## Phase 6 — Release engineering
- [ ] CI builds and signed release artifacts for each supported OS/CPU architecture.
- [ ] Windows, macOS, Linux, and Android release packages.
- [ ] Platform-specific install and update guides.
- [ ] Release checksums, signatures, changelog, and rollback instructions.

## Release rule

A checkbox becomes complete only after the feature has code, tests, and documented platform-specific verification. A UI placeholder is not a completed runtime feature.
