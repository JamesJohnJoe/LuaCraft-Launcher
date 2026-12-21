# Catalogues

Catalogue data is separate from installed game files and user profiles.

- java/: Java game version metadata, aliases, snapshots, release channels, and loader compatibility indexes.
- bedrock/: Bedrock version metadata maintained independently from Java.
- mods/: Java mod indexes and modpack indexes, including source, loader, game-version, and dependency metadata.
- controllers/: gamepad/controller mappings and user presets.

A catalogue entry is metadata, not a game installer. Every downloadable entry must be validated against a trusted source and include provenance and integrity metadata where available.

The supplied FCL APK includes a version list, version alias data, unlisted-version metadata, and separate mod/modpack catalogue files. LuaCraft adopts that separation but will use independently maintained catalogues and data sources.
