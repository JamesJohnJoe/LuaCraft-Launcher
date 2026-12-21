# Android platform packaging

The supplied FCL APK includes native-library directories for these Android ABIs:
- arm64-v8a
- armeabi-v7a
- x86
- x86_64

LuaCraft uses this as a packaging lesson, not as permission to reuse FCL shared libraries.

Planned Android package contents:
- Defold-based Lua 3D launcher UI;
- Android-specific storage, download, account handoff, and process adapters;
- JVM/runtime manager for Java Edition, with supported Java major versions selected per Minecraft profile;
- JNI/native dependencies grouped by ABI;
- renderer backends selected using device capability checks;
- Bedrock profile/add-on manager with platform-permission-aware import.

Android scoped storage, app sandboxing, ABI support, and JVM compatibility must be tested on real devices. A universal APK is not assumed until all included ABIs and features pass testing.
