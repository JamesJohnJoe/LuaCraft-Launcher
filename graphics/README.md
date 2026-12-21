# Graphics subsystem

The supplied FCL APK contains multiple Android graphics/native components, including EGL/GLES, ANGLE, Mesa, GL4ES and Vulkan-related libraries. This suggests a renderer abstraction is better than hard-wiring one graphics implementation.

LuaCraft should separate:
- renderer discovery and GPU capability checks;
- edition-specific shader support;
- shader-pack import and compatibility checks;
- quality presets (low, balanced, high);
- advanced controls only when supported by the active renderer;
- performance diagnostics and safe fallback paths.

Java shader packs and Bedrock graphics packs are different formats and must be handled by separate adapters. A shader preset in the LuaCraft launcher does not automatically alter the game's renderer. The selected game/renderer must expose a supported configuration path.

No graphics runtime binaries or shader packs are included in this repository yet.
