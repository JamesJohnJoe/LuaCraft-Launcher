# LuaCraft Launcher

A cross-platform, Lua-driven launcher project for managing **Minecraft Java Edition** and **Minecraft Bedrock Edition** as separate environments.

> **Project status: early prototype.** The recommended 3D Lua interface is in the Defold project under defold/. The repository now follows a modular, FCL-inspired organization for runtime dependencies, game-version catalogues, mod catalogues, user profiles, graphics, and platform-specific builds. The supplied FCL APK is a structural reference only; none of its proprietary application code or bundled binaries are copied here.

## Start the 3D Lua prototype on Windows

1. Install the Defold Editor from https://defold.com/download/.
2. Open Defold and choose Open Project.
3. Select defold/game.project from this repository.
4. Build and run the project from the editor.

The 3D prototype includes a block-built avatar, 3D scene, orbit camera, Java/Bedrock HUD, language selector, and theme selector. It is the launcher interface; the first Windows Java game-file installer is now available under installer/windows/.

## Install Minecraft Java Edition on Windows

The repository includes a Windows-first vanilla Java Edition installer.

1. Download and extract this repository ZIP.
2. Install Python 3.10 or newer from https://www.python.org/downloads/windows/ if needed.
3. Double-click `installer/windows/Install-LuaCraft-Java.bat`.
4. Choose a Java Edition version from Mojang's live version list.
5. Let it download the client, libraries, assets, native libraries, and (optionally) the matching Mojang Java runtime.

The default Java data folder is `%APPDATA%\\.luacraft\\java`. This is only the Java Edition installation tree; Bedrock is kept separate. The installer does not yet install mod loaders or launch the game. Microsoft sign-in and the Play flow are separate upcoming features. See [Windows installer guide](installer/README.md).

## FCL-inspired project organization

The supplied FCL APK keeps its Java runtimes, LWJGL/JNA libraries, game-version metadata, mod/modpack catalogues, controller mappings, graphics/native libraries, and Android ABI folders separate. LuaCraft adopts that separation while adding independent Bedrock and desktop platform areas.

## Repository layout

    .
    ├── defold/                 # 3D Lua launcher interface
    │   ├── game.project
    │   ├── main/               # 3D scene, camera controller, HUD
    │   ├── assets/models/
    │   └── input/
    ├── launcher/               # Earlier 2D LÖVE prototype
    ├── runtime/                # JVM, LWJGL, JNA, native dependency manager
    ├── catalogs/
    │   ├── java/               # Java versions and aliases
    │   ├── bedrock/            # Separate Bedrock version catalogue
    │   ├── mods/               # Java mods and modpacks
    │   └── controllers/        # Controller mappings
    ├── profiles/
    │   ├── java/               # Isolated Java game profiles
    │   └── bedrock/            # Isolated Bedrock profiles
    ├── graphics/               # Renderer adapters and shader settings
    ├── java/                   # Java Edition subsystem notes
    ├── bedrock/                # Bedrock Edition subsystem notes
    ├── platforms/
    │   ├── android/            # Android ABI/runtime packaging
    │   ├── windows/
    │   ├── linux/
    │   └── macos/
    └── docs/
        ├── ARCHITECTURE.md
        ├── ROADMAP.md
        └── FCL-APK-STRUCTURE-REFERENCE.md

## Design rules

- Java and Bedrock game versions, installation folders, profiles, and content libraries must remain separate.
- Lua controls the launcher. A real JVM executes Minecraft Java Edition and Java mods.
- Java mod archives require metadata inspection and dependency checks; a JAR file extension alone is not proof of compatibility.
- Bedrock add-ons use Bedrock-specific package manifests and APIs. They are not Java mods.
- Java and Bedrock shader formats require separate compatibility adapters.
- Runtime/native dependencies must be selected by OS, architecture, and ABI.
- Platform builds must be produced and tested separately for Android, Windows, Linux, and macOS.
- Marketplace access must respect official Microsoft/Minecraft authentication, ownership, licensing, and DRM.

## Important status notes

The current 3D screen is a launcher showcase, not a reimplementation of Minecraft rendering or gameplay in Lua. The repository does not yet include a working JVM installer, Minecraft downloader, loader installer, Bedrock game launcher, Marketplace integration, universal add-on converter, or installable release packages.

See [Architecture](docs/ARCHITECTURE.md), [Roadmap](docs/ROADMAP.md), and [FCL APK structure reference](docs/FCL-APK-STRUCTURE-REFERENCE.md).
