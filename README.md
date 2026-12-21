# LuaCraft Launcher

A cross-platform, Lua-driven launcher project for managing **Minecraft Java Edition** and **Minecraft Bedrock Edition** as separate environments.

> **Project status: early prototype.** The recommended 3D Lua interface is now in `defold/` and uses the Defold engine. The old `launcher/` directory is a legacy LÖVE 2D prototype. The repository does **not** yet download or launch Minecraft, install mod loaders, execute Java mods, run Bedrock, access the Bedrock Marketplace, or convert arbitrary Java mods and Bedrock add-ons.

## Start the 3D Lua prototype on Windows

1. Install the **Defold Editor** from https://defold.com/download/.
2. Open Defold and choose **Open Project**.
3. Select `defold/game.project` from this repository.
4. Build and run the project from the editor.

See [the Defold project guide](defold/README.md) for controls and details. The 3D prototype includes a block-built avatar, a 3D scene, mouse/touch orbit camera, and a clickable Java/Bedrock launcher HUD.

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

## Repository layout

```
.
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── defold/                 # Recommended 3D Lua project
│   ├── game.project
│   ├── main/               # 3D scene, camera controller, HUD
│   ├── assets/models/      # Reusable 3D block model
│   └── input/
├── launcher/               # Older 2D LÖVE prototype
├── java/                   # Java Edition subsystem notes
├── bedrock/                # Bedrock Edition subsystem notes
├── platforms/               # Platform packaging plan
└── docs/
    ├── ARCHITECTURE.md
    └── ROADMAP.md
```

## Prototype controls

- Drag the left mouse button to orbit the 3D showcase.
- Press **R** to reset the camera.
- Use the HUD to select Java or Bedrock mode.
- Cycle English, Filipino, Pirate, and Villager language labels.
- Cycle the accent theme.

## Important compatibility boundaries

- **Java Edition:** Java mods run on a JVM and depend on Minecraft internals and loader APIs. A Lua launcher can inspect and manage them, but cannot make arbitrary Java bytecode run as Lua. A platform-specific JVM/runtime and launch adapter are required.
- **Bedrock Edition:** Bedrock add-ons use Bedrock-specific manifests, resource/behavior pack formats, and scripting APIs. They are not Java mods.
- **Conversion:** Only selected assets or simple data can be converted. Scripts, mechanics, renderers, and proprietary features may have no equivalent. Conversion must be opt-in and report partial/unsupported features.
- **Marketplace:** Official sign-in, entitlement checks, purchases, downloads, and DRM must use Microsoft/Minecraft-supported mechanisms. This project will not bypass them.
- **Shaders:** Shader support depends on the edition, renderer, GPU, and platform. A single shader pack is not universally compatible with Java and Bedrock.

The 3D screen is a LuaCraft launcher showcase, **not a reimplementation of Minecraft's renderer or gameplay in Lua**. The real Java game still requires the JVM. See [Architecture](docs/ARCHITECTURE.md) and [Roadmap](docs/ROADMAP.md) before implementing runtime features.
