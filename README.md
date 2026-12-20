# LuaCraft Launcher

A cross-platform, Lua-driven launcher project for managing **Minecraft Java Edition** and **Minecraft Bedrock Edition** as separate environments.

> **Project status: early prototype / scaffolding.** The repository currently contains a small LÖVE (Lua) UI prototype and architecture notes. It does **not** yet download or launch Minecraft, install mod loaders, execute Java mods, run Bedrock, access the Bedrock Marketplace, or convert arbitrary Java mods and Bedrock add-ons.

## Project goals

- Target Android, Windows, macOS, and Linux through platform-specific builds.
- Keep Java and Bedrock installations, versions, profiles, settings, and content libraries strictly separate.
- Use Lua for launcher UI, profile management, and orchestration.
- Use a real JVM to run Minecraft Java and Java mods. Lua is not a replacement JVM.
- Detect Java `.jar` mods and their loader/version requirements through metadata adapters.
- Support staged integrations for Forge, Fabric, NeoForge, Quilt, and legacy loaders where feasible.
- Manage Bedrock `.mcaddon`, `.mcpack`, and `.mcworld` files and their manifests.
- Offer an optional, clearly-labeled Java/Bedrock asset-conversion workflow for content that can actually be translated.
- Add built-in shader presets, user-installed shader packs, and renderer-specific settings.
- Provide performance profiles and an in-game/launcher language selector, including playful easter-egg translations.

## Current repository layout

```
.
├── README.md
├── LICENSE
├── .gitignore
├── CONTRIBUTING.md
├── docs/
│   ├── ARCHITECTURE.md
│   └── ROADMAP.md
├── launcher/
│   ├── conf.lua
│   ├── main.lua
│   ├── core/
│   │   ├── catalog.lua
│   │   ├── mod_scanner.lua
│   │   └── translations.lua
│   └── ui/
│       └── theme.lua
├── java/
│   └── README.md
├── bedrock/
│   └── README.md
└── platforms/
    └── README.md
```

## Run the current UI prototype

Install [LÖVE](https://love2d.org/) for your operating system, then run the launcher directory:

```sh
love launcher
```

The prototype has Java / Bedrock tabs, a theme, and language selection. Its version entries are illustrative UI data only; they are not a live version manifest or download catalogue.

## Important compatibility boundaries

- **Java Edition:** Java mods run on a JVM and depend on Minecraft internals and loader APIs. A Lua launcher can inspect and manage them, but cannot make arbitrary Java bytecode run as Lua. A platform-specific JVM/runtime and launch adapter are required.
- **Bedrock Edition:** Bedrock add-ons use Bedrock-specific manifests, resource/behavior pack formats, and scripting APIs. They are not Java mods.
- **Conversion:** Only selected assets or simple data can be converted. Scripts, mechanics, renderers, and proprietary features may have no equivalent. Conversion must be opt-in and report partial/unsupported features.
- **Marketplace:** Official sign-in, entitlement checks, purchases, downloads, and DRM must use Microsoft/Minecraft-supported mechanisms. This project will not bypass them.
- **Shaders:** Shader support depends on the edition, renderer, GPU, and platform. A single shader pack is not universally compatible with Java and Bedrock.

See [Architecture](docs/ARCHITECTURE.md) and [Roadmap](docs/ROADMAP.md) before implementing runtime features.
