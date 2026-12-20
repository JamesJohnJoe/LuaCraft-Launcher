# Contributing

Thanks for helping with LuaCraft Launcher.

## Before opening a pull request

1. Keep Java Edition and Bedrock Edition data and code paths separate.
2. Do not claim a loader, game version, shader, or Marketplace flow works until it has been tested on the relevant platform.
3. Never bundle Minecraft game files, proprietary runtimes, paid Marketplace content, or assets without redistribution rights.
4. Keep platform-specific code behind adapters where possible.
5. Document which platform and game versions you tested.

## Development principles

- Lua manages launcher workflows; the JVM executes Java Edition and Java mods.
- Bedrock add-ons must be handled using Bedrock formats and supported APIs.
- Conversions must preserve originals and report unsupported content.
- Do not store Microsoft passwords or tokens in source control or plain-text logs.
- Include tests for metadata parsing and profile isolation as those modules are implemented.
