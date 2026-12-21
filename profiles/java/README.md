# Java profiles

Each Java profile owns its own game version, loader, JVM choice, launch options, and content roots.

Suggested profile layout:

    profiles/java/<profile-id>/
      profile.json
      game/
      mods/
      resourcepacks/
      shaderpacks/
      saves/
      config/
      logs/

Do not share mutable config or mods between profiles by default. A profile can optionally reference a shared read-only library cache to avoid duplicate downloads.
