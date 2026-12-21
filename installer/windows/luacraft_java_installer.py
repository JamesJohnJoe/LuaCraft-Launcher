#!/usr/bin/env python3
"""Windows-first Minecraft Java Edition installer for LuaCraft."""
import concurrent.futures
import hashlib
import json
import os
import platform
import re
import shutil
import sys
import time
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

MANIFEST_URL = "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"
RUNTIME_INDEX_URL = "https://piston-meta.mojang.com/v1/products/java-runtime/2ec0cc96c44e5a76b9c8b7c39df7210883d12871/all.json"
ASSET_BASE = "https://resources.download.minecraft.net"
USER_AGENT = "LuaCraftLauncher/0.1"
WORKERS = 8
CHUNK = 1024 * 1024


def default_root():
    return Path(os.environ.get("APPDATA", str(Path.home()))) / ".luacraft" / "java"


def get_json(url, expected_sha1=None):
    if not url.startswith("https://"):
        raise ValueError("Refusing non-HTTPS URL: " + url)
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        data = response.read()
    if expected_sha1 and hashlib.sha1(data).hexdigest().lower() != expected_sha1.lower():
        raise ValueError("SHA-1 mismatch for " + url)
    return json.loads(data.decode("utf-8"))


def safe_path(root, relative):
    if not isinstance(relative, str) or not relative:
        raise ValueError("Empty path in Mojang metadata")
    if "\\" in relative or relative.startswith("/") or re.match(r"^[A-Za-z]:", relative):
        raise ValueError("Unsafe metadata path: " + relative)
    parts = PurePosixPath(relative).parts
    if any(part in ("", ".", "..") for part in parts):
        raise ValueError("Unsafe metadata path: " + relative)
    base = root.resolve()
    target = root.joinpath(*parts)
    if os.path.commonpath([str(base), str(target.resolve())]) != str(base):
        raise ValueError("Path escapes install directory: " + relative)
    return target


def sha1_file(path):
    digest = hashlib.sha1()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(CHUNK), b""):
            digest.update(block)
    return digest.hexdigest()


def download(url, destination, expected_sha1=None, expected_size=None):
    if not url.startswith("https://"):
        raise ValueError("Refusing non-HTTPS URL: " + url)
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.is_file():
        size_ok = expected_size is None or destination.stat().st_size == int(expected_size)
        hash_ok = not expected_sha1 or sha1_file(destination).lower() == expected_sha1.lower()
        if size_ok and hash_ok:
            return

    partial = destination.with_name(destination.name + ".part")
    last_error = None
    for attempt in range(1, 4):
        try:
            if partial.exists():
                partial.unlink()
            request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            digest = hashlib.sha1()
            total = 0
            with urllib.request.urlopen(request, timeout=90) as response:
                with partial.open("wb") as output:
                    while True:
                        block = response.read(CHUNK)
                        if not block:
                            break
                        output.write(block)
                        digest.update(block)
                        total += len(block)
            if expected_size is not None and total != int(expected_size):
                raise ValueError("Size mismatch for " + destination.name)
            if expected_sha1 and digest.hexdigest().lower() != expected_sha1.lower():
                raise ValueError("SHA-1 mismatch for " + destination.name)
            os.replace(partial, destination)
            return
        except Exception as error:
            last_error = error
            if partial.exists():
                partial.unlink()
            if attempt < 3:
                time.sleep(attempt)
    raise RuntimeError("Download failed for " + url + ": " + str(last_error))


def is_allowed(entry):
    rules = entry.get("rules")
    if not rules:
        return True
    allowed = False
    machine = platform.machine().lower()
    arch = "x86_64" if machine in ("amd64", "x86_64", "arm64", "aarch64") else "x86"
    for rule in rules:
        os_rule = rule.get("os", {})
        if os_rule.get("name") not in (None, "windows"):
            continue
        if os_rule.get("arch") and os_rule.get("arch") != arch:
            continue
        version_regex = os_rule.get("version")
        if version_regex and not re.search(version_regex, platform.version()):
            continue
        if any(bool(value) for value in rule.get("features", {}).values()):
            continue
        allowed = rule.get("action") == "allow"
    return allowed


def maven_path(coordinate):
    extension = "jar"
    if "@" in coordinate:
        coordinate, extension = coordinate.rsplit("@", 1)
    parts = coordinate.split(":")
    if len(parts) < 3:
        raise ValueError("Invalid Maven coordinate: " + coordinate)
    group, artifact, version = parts[:3]
    classifier = parts[3] if len(parts) > 3 else None
    filename = artifact + "-" + version + (("-" + classifier) if classifier else "") + "." + extension
    return "/".join((group.replace(".", "/"), artifact, version, filename))


def download_many(tasks, label):
    if not tasks:
        print(label + ": nothing to download.")
        return
    print(label + ": checking/downloading " + str(len(tasks)) + " file(s)...")
    errors = []
    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = [pool.submit(download, *task) for task in tasks]
        for future in concurrent.futures.as_completed(futures):
            done += 1
            try:
                future.result()
            except Exception as error:
                errors.append(str(error))
            if done == len(futures) or done % 10 == 0:
                print("  " + str(done) + "/" + str(len(futures)))
    if errors:
        raise RuntimeError(label + " failed:\n" + "\n".join(errors[:10]))


def extract_native(archive_path, destination, excludes):
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive_path) as archive:
        for member in archive.infolist():
            name = member.filename.replace("\\", "/")
            if not name or name.endswith("/") or name.startswith("META-INF/"):
                continue
            if any(name == item or name.startswith(item.rstrip("/") + "/") for item in excludes):
                continue
            target = safe_path(destination, name)
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(member) as source, target.open("wb") as output:
                shutil.copyfileobj(source, output)



def install_mojang_runtime(component, root):
    """Install the selected version's Mojang-managed Java runtime for Windows."""
    machine = platform.machine().lower()
    if machine in ("arm64", "aarch64"):
        platform_key = "windows-arm64"
    elif machine in ("amd64", "x86_64"):
        platform_key = "windows-x64"
    else:
        platform_key = "windows-x86"

    print("Looking up Mojang Java runtime " + component + " for " + platform_key + "...")
    index = get_json(RUNTIME_INDEX_URL)
    candidates = index.get(platform_key, {}).get(component, [])
    if not candidates:
        print("No matching runtime is available in Mojang's runtime index.")
        return None

    selected = sorted(
        candidates,
        key=lambda item: item.get("version", {}).get("released", ""),
        reverse=True,
    )[0]
    manifest_info = selected.get("manifest", {})
    runtime_manifest = get_json(
        manifest_info["url"], manifest_info.get("sha1")
    )
    runtime_name = selected.get("version", {}).get("name", "current")
    runtime_root = root / "runtimes" / component / runtime_name

    tasks = []
    directories = []
    links = []
    executables = []
    for relative, item in runtime_manifest.get("files", {}).items():
        destination = safe_path(runtime_root, relative)
        item_type = item.get("type")
        if item_type == "directory":
            directories.append(destination)
        elif item_type == "link":
            links.append((destination, item.get("target", "")))
        elif item_type == "file":
            raw = item.get("downloads", {}).get("raw")
            if not raw or not raw.get("url"):
                raise RuntimeError("Runtime file has no download URL: " + relative)
            tasks.append((raw["url"], destination, raw.get("sha1"), raw.get("size")))
            if item.get("executable"):
                executables.append(destination)

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)

    download_many(tasks, "Mojang Java runtime")

    for destination, target_name in links:
        if not target_name:
            continue
        target = safe_path(runtime_root, target_name)
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists() or destination.is_symlink():
            continue
        try:
            os.symlink(target, destination, target_is_directory=target.is_dir())
        except OSError:
            if target.is_file():
                shutil.copy2(target, destination)
            elif target.is_dir():
                shutil.copytree(target, destination, dirs_exist_ok=True)

    for executable in executables:
        if executable.exists():
            try:
                executable.chmod(executable.stat().st_mode | 0o111)
            except OSError:
                pass

    java_exe = runtime_root / "bin" / "java.exe"
    if not java_exe.is_file():
        raise RuntimeError("Mojang runtime was downloaded but bin/java.exe is missing.")
    print("Installed Mojang Java runtime to " + str(runtime_root))
    return str(java_exe)


def install(version_id, root, install_runtime=True):
    print("Fetching Mojang version manifest...")
    manifest = get_json(MANIFEST_URL)
    entry = next((item for item in manifest.get("versions", []) if item.get("id") == version_id), None)
    if not entry:
        raise ValueError("Version not found in Mojang's manifest: " + version_id)

    print("Fetching metadata for " + version_id + "...")
    metadata = get_json(entry["url"], entry.get("sha1"))
    version_dir = root / "versions" / version_id
    version_dir.mkdir(parents=True, exist_ok=True)

    client = metadata.get("downloads", {}).get("client")
    if not client or not client.get("url"):
        raise RuntimeError("This version has no downloadable client JAR.")
    client_path = version_dir / (version_id + ".jar")
    print("Downloading Minecraft client...")
    download(client["url"], client_path, client.get("sha1"), client.get("size"))

    library_tasks = []
    native_archives = []
    machine = platform.machine().lower()
    arch = "64" if machine in ("amd64", "x86_64", "arm64", "aarch64") else "32"

    for library in metadata.get("libraries", []):
        if not is_allowed(library):
            continue
        downloads = library.get("downloads", {})
        artifact = downloads.get("artifact")
        if artifact and artifact.get("url") and artifact.get("path"):
            target = safe_path(root / "libraries", artifact["path"])
            library_tasks.append((artifact["url"], target, artifact.get("sha1"), artifact.get("size")))
        elif library.get("name"):
            relative = maven_path(library["name"])
            base_url = library.get("url") or "https://libraries.minecraft.net/"
            target = safe_path(root / "libraries", relative)
            library_tasks.append((base_url.rstrip("/") + "/" + relative, target, None, None))

        native_pattern = library.get("natives", {}).get("windows")
        if native_pattern:
            classifier = native_pattern.replace("$" + "{arch}", arch)
            native = downloads.get("classifiers", {}).get(classifier)
            if native and native.get("url") and native.get("path"):
                native_path = safe_path(root / "libraries", native["path"])
                library_tasks.append((native["url"], native_path, native.get("sha1"), native.get("size")))
                excludes = library.get("extract", {}).get("exclude", [])
                native_archives.append((native_path, version_dir / "natives", excludes))

    download_many(library_tasks, "Minecraft libraries")

    print("Extracting Windows native libraries...")
    for archive_path, native_dir, excludes in native_archives:
        extract_native(archive_path, native_dir, excludes)

    asset_index = metadata.get("assetIndex")
    if asset_index and asset_index.get("url"):
        index_id = asset_index.get("id", version_id)
        index_path = root / "assets" / "indexes" / (index_id + ".json")
        print("Downloading asset index...")
        download(asset_index["url"], index_path, asset_index.get("sha1"), asset_index.get("size"))
        with index_path.open("r", encoding="utf-8") as handle:
            asset_data = json.load(handle)
        asset_tasks = []
        for obj in asset_data.get("objects", {}).values():
            digest = obj.get("hash")
            if not digest or len(digest) < 2:
                continue
            target = root / "assets" / "objects" / digest[:2] / digest
            url = ASSET_BASE + "/" + digest[:2] + "/" + digest
            asset_tasks.append((url, target, digest, obj.get("size")))
        download_many(asset_tasks, "Minecraft assets")

    log_file = metadata.get("logging", {}).get("client", {}).get("file")
    if log_file and log_file.get("url"):
        log_id = log_file.get("id", "client.xml")
        log_path = root / "assets" / "log_configs" / log_id
        download(log_file["url"], log_path, log_file.get("sha1"), log_file.get("size"))

    json_path = version_dir / (version_id + ".json")
    with json_path.open("w", encoding="utf-8") as handle:
        json.dump(metadata, handle, indent=2, ensure_ascii=False)

    java_component = metadata.get("javaVersion", {}).get("component")
    java_major = metadata.get("javaVersion", {}).get("majorVersion")
    java_runtime = None
    if install_runtime and java_component:
        try:
            java_runtime = install_mojang_runtime(java_component, root)
        except Exception as error:
            print("WARNING: Could not install the matching Java runtime: " + str(error))
            print("The Minecraft game files are installed; configure a compatible Java runtime separately.")

    record = {
        "edition": "java",
        "version": version_id,
        "versionType": entry.get("type"),
        "installedAtUnix": int(time.time()),
        "installRoot": str(root),
        "clientJar": str(client_path),
        "versionJson": str(json_path),
        "requiredJavaMajor": java_major,
        "javaRuntime": java_runtime,
        "installer": "LuaCraft Windows Java installer",
    }
    with (version_dir / "luacraft-install.json").open("w", encoding="utf-8") as handle:
        json.dump(record, handle, indent=2)

    print("\nInstalled Minecraft Java " + version_id + " successfully.")
    print("Location: " + str(root))
    if record["requiredJavaMajor"]:
        print("Required Java major version: " + str(record["requiredJavaMajor"]))
        print("A compatible Java runtime is required to play.")
    print("Game launching and Microsoft account sign-in are not included yet.")


def main():
    if os.name != "nt":
        print("This first installer is for Windows. Other platform installers are planned.")
        return 2

    root = default_root()
    print("LuaCraft — Minecraft Java Edition installer")
    print("Default install folder: " + str(root))
    custom = input("Press Enter to use this folder, or type a different folder: ").strip()
    if custom:
        root = Path(custom).expanduser()
        if not root.is_absolute():
            print("Please enter an absolute folder path.")
            return 2
    root.mkdir(parents=True, exist_ok=True)

    include_snapshots = input("Include snapshots in the version list? (y/N): ").strip().lower() == "y"
    install_runtime = input("Install the matching Mojang Java runtime when available? (Y/n): ").strip().lower() != "n"
    try:
        print("\nLoading available versions from Mojang...")
        manifest = get_json(MANIFEST_URL)
        latest = manifest.get("latest", {}).get("release", "")
        versions = manifest.get("versions", [])
        if not include_snapshots:
            versions = [item for item in versions if item.get("type") == "release"]
        print("\nLatest release: " + (latest or "unknown"))
        print("Recent versions:")
        for item in versions[:35]:
            suffix = "  < latest" if item.get("id") == latest else ""
            print("  " + item.get("id", "") + " [" + item.get("type", "") + "]" + suffix)
        selected = input("\nMinecraft version to install: ").strip()
        if not selected:
            print("No version selected.")
            return 0
        install(selected, root, install_runtime=install_runtime)
        return 0
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    except Exception as error:
        print("\nINSTALLATION ERROR: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
