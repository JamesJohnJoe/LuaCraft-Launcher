# Bedrock profiles

Bedrock profiles are independent from Java profiles and have their own version and content rules.

Suggested profile layout:

    profiles/bedrock/<profile-id>/
      profile.json
      worlds/
      resource_packs/
      behavior_packs/
      development_resource_packs/
      development_behavior_packs/
      backups/

Actual folder locations and install operations are platform-specific. Use documented application/file access mechanisms and never assume every platform permits direct modification of the Bedrock installation.
