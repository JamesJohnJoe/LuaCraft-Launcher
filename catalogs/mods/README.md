# Java mod and modpack catalogues

Mod and modpack indexes are separate from Minecraft version catalogues and from the user's installed mods directory.

A mod record should contain, where available:
- stable project and file identifiers;
- display name and version;
- source/provider and canonical page;
- supported Minecraft versions;
- supported loader(s);
- required dependencies;
- optional dependencies and conflicts;
- file checksum and release status;
- license/redistribution notes.

A modpack record should refer to component project/file identifiers and installation overrides rather than copying files into the catalogue. Validate archives and show missing, incompatible, duplicate, or conflicting dependencies before enabling a profile.

The supplied FCL APK includes separate mod and modpack CSV catalogue assets. LuaCraft will use its own structured format and independent sources.
