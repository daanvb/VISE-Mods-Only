"""Package only the reviewed upstream modding runtime, never trainer extras."""
from __future__ import annotations

import argparse
import hashlib
import struct
from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile

def add_file(files, path, name, *, pe=False):
    name = PurePosixPath(name)
    if name.is_absolute() or ".." in name.parts or str(name) in files:
        raise ValueError(f"Invalid or duplicate bundle path: {name}")
    if not path.is_file():
        raise FileNotFoundError(path)
    data = path.read_bytes()
    if not data:
        raise ValueError(f"Empty bundle input: {path}")
    if pe:
        # Independently check the native outputs are Windows x64 PE files.
        offset = struct.unpack_from("<I", data, 0x3C)[0] if len(data) >= 64 else 0
        if (data[:2] != b"MZ" or offset < 64 or offset + 26 > len(data)
                or data[offset:offset+4] != b"PE\x00\x00"
                or struct.unpack_from("<H", data, offset+4)[0] != 0x8664
                or struct.unpack_from("<H", data, offset+24)[0] != 0x20B):
            raise ValueError(f"Not a Windows x64 PE: {path}")
    files[str(name)] = data

def package(upstream, build, dist, upstream_sha, overlay_sha):
    dist.mkdir(parents=True, exist_ok=True)
    files = {}
    native_outputs = {
        "runtime/vise_core.dll": "core/Release/vise_core.dll",
        "runtime/ViceHook.dll": "compat/Release/ViceHook.dll",
        "runtime/plugins/vise-menu.asi": "plugins/vise-menu/Release/vise-menu.asi",
        "runtime/plugins/vise-luau.asi": "plugins/luau/Release/vise-luau.asi",
        "optional/loader/xinput1_4.dll": "adapters/xinput1_4/Release/xinput1_4.dll",
        "optional/plugins/vise-mnk.asi": "plugins/vise-mnk/Release/vise-mnk.asi",
        "optional/plugins/vise-vfs.asi": "plugins/vise-vfs/Release/vise-vfs.asi",
        "optional/plugins/vise_table_merge.dll": "plugins/vise-vfs/Release/vise_table_merge.dll",
        "optional/plugins/vise-textures.asi": "plugins/vise-textures/Release/vise-textures.asi",
    }
    for dest, source in native_outputs.items():
        add_file(files, build / source, dest, pe=True)

    # Follow upstream's shared-library allowlist; never package example scripts,
    # player-derived atlases, Kerosene, the console, or another menu binary.
    for filename in ("1.0.2.1.json", "natives.1.0.2.1.json"):
        add_file(files, upstream / "profiles" / filename, "runtime/profiles/" + filename)
    lib_dir = upstream / "scripts/lib"
    for required in ("vise_helpers.luau", "math_helpers.luau", "entity_meta.luau", "prompt_hub.luau"):
        if not (lib_dir / required).is_file():
            raise FileNotFoundError(lib_dir / required)
    for pattern in ("*.luau", "*.png"):
        for path in sorted(lib_dir.glob(pattern)):
            if path.name not in {"ui_kit_font_game.luau", "ui_kit_atlas_game.png"}:
                add_file(files, path, "runtime/scripts/lib/" + path.name)
    for path in sorted((upstream / "plugins/vise-menu/locales").glob("*.json")):
        add_file(files, path, "runtime/plugins/locales/" + path.name)
    add_file(files, upstream / "LICENSE", "licenses/VISE.txt")
    add_file(files, upstream / "docs/licenses/vicehook.txt", "licenses/ViceHook.txt")
    add_file(files, build / "_deps/vise_luau-src/LICENSE.txt", "licenses/Luau.txt")
    add_file(files, build / "_deps/vise_imgui-src/LICENSE.txt", "licenses/ImGui.txt")

    readme = f"""VISE Mods Only — optional matched Windows x64 runtime update
Upstream: {upstream_sha}
Overlay:  {overlay_sha}

Use the standalone vise-menu.asi if you only want to update the menu.
This archive contains the same restricted menu plus upstream VISE Core,
ViceHook, Luau runtime, matching profiles and shared libraries.
Optional plugin and loader updates are stored outside the runtime directory.

Close VODKA/the game, back up your saves and existing runtime files first.
Extract into a separate staging directory, not directly into your game.
Use runtime/ as a file-by-file update source for your existing compatible VISE
installation. Replace the matched core, ViceHook, menu and Luau together.
Merge only the matching upstream profiles, shared libraries and locale files;
keep custom files and back up any locally modified shared modules.

Only update optional/plugins entries that you already use. Do not enable
additional plugins merely because they are provided. New declarative XML/PSIN
patch discovery in optional vise-vfs is off by default; only opt in with
[vfs] enable_xml_patches = true in your existing vise-vfs.ini if you want it.
Invalid preset manifests or state (including package presets) block XML patch
application until repaired. New package VFS assets also require an explicit
[vfs] enable_package_assets = true. New package byte-range overlays require a
separate enable_byte_ranges = true under [vfs]; exact normalized full title
paths only, no matching unrelated archives by suffix. To use an actual virtual
game drive with DirectStorage after opting in, explicitly set process environment
VISE_MODS_ONLY_VIRTUAL_GAME_DRIVE (e.g. G:) to that drive; it must not exist
in Windows. Other paths remain stock. New package shared-table merges require
a separate [vfs] enable_table_merge = true; they generate only a cache under
mods/.vise_cache/tables and mods/.vise_cache/table-paths. Copy the matched
vise_table_merge.dll next to vise-vfs.asi if updating VFS. Disabled or absent
contributions leave both caches untouched and unserved; unexpected cache files
block serving. The new archive-copy/stock-entry alias feature (entries/entries.json)
is deliberately unavailable even when enabled in an old config; the v2 helper
ABI handles shared tables only. Existing opt-in shared tables and loose mod
assets remain supported. New .like sidecars are only used with installed model mods. Optional vise-textures can discover .dgtex
files in active, validated mod packages; disable any package you do not intend
to use. Existing loose texture mods still work. Early Darner/Suspect Native
cache-mode and kernelbase import hooking is disabled by default; if explicitly
needed for enabled texture mods, set VISE_MODS_ONLY_NATIVE_TEXTURE_BRIDGE=1
in the game process environment. Otherwise leave it unset.
New automatic declarative modshop and timecycle startup changes are off by
default. Opt in separately in vise.ini under [vise] only if desired:
enable_declarative_modshop = true
enable_declarative_timecycle = true
The scripting APIs remain available for third-party mods; no presets are
included. Timecycle discovery ignores hidden loose files and invalid/disabled
packages.
The loader can also recognize installed DLLs importing ViceHook. With plugin
watch disabled, installed .asi plugins exporting vise_plugin_start_early may
start before normal plugin init (including optional vise-textures, which still
stands by without texture files). Certain other supported runners also scan
their mods folder for ASIs. Keep only trusted intended mods in those directories. Update optional/loader
only if your existing xinput1_4.dll is VISE's own compatible proxy; preserve
any VODKA or third-party proxy and chain configuration. This is not a full
launcher installer and does not replace VicePatch.dll or the game executable.

No Kerosene, console, example mods, trainer UI, new auto-running scripts,
VISE Manager desktop app/updater or launcher config is included. The new core skip_intro_videos setting defaults off; no trainer control pipe or
generic row-action/state API is enabled. The stock full gameplay input lock
is disabled, including the new global player-control native; the menu only
suppresses overlapping navigation controls while open. Frame-gen safe mode
can route third-party HUD and pause UI through the external menu overlay
(requires matched core and menu). Native VISE Settings remains a core-config
page, not a trainer; settings changes require user interaction. VISE Core no
longer contacts GitHub to check upgrades; it may read an existing local version
hint, but this archive does not include one. The shared
Luau UI kit supports a [luau] mods_key value (default F7), not a trainer hotkey. The shared Mods Hub controller shortcut is now RB +
D-Pad Down. Stock trainer OFF/ON/SAVE startup controls, persisted settings and automatic
row dispatch are disabled, including in extension rows. Stock studio capture,
its spawns, world changes, curtain and full input capture are disabled. Existing
menu controller navigation and renderer fixes remain; gamepad shortcut preference
is a menu toggle only. Third-party extensions
retain their own native/Luau controls and storage. The new unproven GPU
in-place texture hook and first-chance exception logging callback are not
enabled; existing dictionary replacement remains available. Native memory access
keeps fresh read/write protection checks rather than stale cached permissions. The opt-in external developer eval remains request
scoped, with no resident developer VM or developer tick.
Script/package watches keep safe serial fallback scanning when Windows native
notifications are unavailable; edits may take several seconds to reload.
Optional textures support replacement-only file views on compatible runners;
the ZIP contains no textures or other game assets. Stock core and optional plugins expose mod APIs
and may change game behavior when explicitly used by mods. Existing mods
remain your responsibility. Offline CI tests passed; in-game validation
is still required. Nothing is installed automatically.
"""
    files["README.txt"] = readme.encode("utf-8")
    files["SHA256SUMS.txt"] = "".join(
        f"{hashlib.sha256(data).hexdigest()}  {name}\n"
        for name, data in sorted(files.items())
    ).encode("utf-8")
    archive = dist / "VISE-Mods-Only-Runtime-windows-x64.zip"
    with ZipFile(archive, "w", ZIP_DEFLATED) as z:
        for name, data in sorted(files.items()):
            z.writestr(name, data)
    with ZipFile(archive) as z:
        if z.testzip() is not None or set(z.namelist()) != set(files):
            raise RuntimeError("Runtime archive verification failed")
        for name, data in files.items():
            if hashlib.sha256(z.read(name)).digest() != hashlib.sha256(data).digest():
                raise RuntimeError(f"Runtime archive byte verification failed: {name}")
    menu = files["runtime/plugins/vise-menu.asi"]
    (dist / "vise-menu.asi").write_bytes(menu)
    (dist / "LICENSE").write_bytes(files["licenses/VISE.txt"])
    (dist / "build-info.txt").write_text(
        f"SHA256: {hashlib.sha256(menu).hexdigest()}\n"
        f"Runtime ZIP SHA256: {hashlib.sha256(archive.read_bytes()).hexdigest()}\n"
        f"Upstream: {upstream_sha}\nOverlay: {overlay_sha}\n"
        "Selected offline tests passed; in-game validation pending.\n", encoding="utf-8"
    )
    print(f"Prepared standalone restricted menu and verified runtime archive: {archive}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream", type=Path, required=True)
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--dist", type=Path, required=True)
    parser.add_argument("--upstream-sha", required=True)
    parser.add_argument("--overlay-sha", required=True)
    args = parser.parse_args()
    package(args.upstream, args.build, args.dist, args.upstream_sha, args.overlay_sha)
