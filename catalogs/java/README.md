# Java version catalogue

Store official Java Edition version metadata separately from installed profiles.

Planned information per version:
- version ID and user-facing alias;
- release type (release, snapshot, pre-release, historical or experimental);
- release timestamp;
- metadata source and last-checked time;
- required Java major version;
- client download, library, and asset metadata references;
- support status for each loader adapter.

Do not hardcode a static list as the source of truth. Fetch and cache authoritative version metadata and retain a source timestamp. Historical or unlisted versions should be clearly labeled and must not silently replace official releases.
