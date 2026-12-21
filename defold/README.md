# LuaCraft 3D Lua prototype (Defold)

This is the new 3D Lua prototype. It uses the Defold engine rather than the older LÖVE 2D prototype in the repository's `launcher/` folder.

## Open on Windows 10

1. Download and install the **Defold Editor** from https://defold.com/download/.
2. Open Defold.
3. Choose **Open Project**.
4. Select this folder's `game.project` file.
5. Press **Project ▸ Build** (or Ctrl+B), then launch the built preview.

The editor is available for Windows, macOS, and Linux. Defold game logic is written in Lua and the engine supports 3D models and camera components.

## Prototype controls

- Drag with the left mouse button to orbit the 3D showcase camera.
- Press **R** to reset the camera.
- Click **Java Edition** or **Bedrock Edition** to change the selected edition.
- Click **Language** to cycle English, Filipino, Pirate, and Villager.
- Click **Theme** to cycle the showcase accent colors.

## What is included

- A 3D scene with a block-built avatar, floor, and floating animated blocks.
- A camera that can be orbited with the mouse.
- A HUD overlay with Java and Bedrock edition selection.
- Starter language and theme controls.

## What is not implemented yet

This is a 3D launcher-interface prototype, not a finished Minecraft reimplementation. It does not yet download Minecraft versions, run the Java JVM, install mod loaders, launch Bedrock, access Marketplace content, convert mods/add-ons, or apply shader packs to Minecraft. The Java game still needs a JVM; a Lua-based launcher does not execute Java bytecode itself.
