# Bedrock Edition subsystem

This directory is reserved for Bedrock Edition-specific version profiles, worlds, add-ons, resource packs, behavior packs, and supported platform integration.

## Planned import support

- `.mcaddon` — add-on package.
- `.mcpack` — resource or behavior pack package.
- `.mcworld` — world package.

The importer must validate package contents, manifests, UUIDs, versions, and declared dependencies before offering installation. Bedrock profiles must remain separate from Java profiles.

## Marketplace

The Marketplace panel may provide an entry point to official Microsoft/Minecraft Marketplace experiences when supported. Authentication, purchases, entitlements, downloads, and DRM must remain within supported official mechanisms. LuaCraft will not bypass Marketplace DRM or copy paid content.

## Platform limitation

Bedrock installation and launch handoff are platform-dependent. Do not assume Android package files or desktop installations can be modified freely. This subsystem is not implemented yet.
