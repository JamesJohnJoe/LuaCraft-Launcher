# Windows Java Edition installer

This is the first real game-file installation component for LuaCraft.

## Run it

1. Download or extract the LuaCraft repository ZIP.
2. Install Python 3.10 or newer if it is not already installed: https://www.python.org/downloads/windows/
3. Double-click `installer/windows/Install-LuaCraft-Java.bat`.
4. Choose the install folder, then enter a Minecraft Java version ID shown in the version list.

The default destination is `%APPDATA%\\.luacraft\\java`. Java data is separate from Bedrock data.

## What it installs

- Official Minecraft Java version metadata.
- The selected Minecraft client JAR.
- Version-specific Java libraries.
- Windows native libraries, extracted into the selected version's `natives` folder.
- The version asset index and referenced asset objects.
- Client logging configuration when declared by the version metadata.

Downloads use HTTPS and are checked against SHA-1 and/or size values supplied by Mojang metadata. Failed or incomplete downloads are retried.

## Current boundary

This installs vanilla Java game files only. It does not yet install Forge, Fabric, NeoForge, Quilt, or legacy mod loaders. It does not launch the game or perform Microsoft account authentication. Those require separate loader adapters and an official Microsoft/Xbox/Minecraft sign-in flow.

This first installer is Windows-only. Android, Linux, macOS, and Bedrock installation workflows are separate platform tasks. Bedrock must be installed/managed through supported Microsoft Store/Xbox/Minecraft channels; LuaCraft does not sideload or bypass Marketplace licensing.

The repository does not bundle Minecraft files; the installer downloads them from Mojang-hosted metadata and download locations.
