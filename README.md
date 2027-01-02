# VISE Mods Only

Unofficial, MIT-licensed fork of [letilav0/VISE](https://github.com/letilav0/VISE) for using the in-game menu to manage third-party mods without built-in trainer features.

**Experimental: Windows offline tests are required for publication; in-game validation remains necessary.** Do not install a stock trainer binary from upstream expecting mods-only behavior.

## What is enabled

- Luau Scripts: enable, disable and hot-reload installed scripts.
- Extensions & Custom Menus: native extension API and Luau JSON menu bridge (for mods such as Living Leonida Traffic).
- Existing menu toggle key/controller and ordinary menu input capture. The default is Insert or F4 when no sibling `Kerosene.asi` is present; otherwise Insert avoids a shortcut collision. To explicitly select F4 (and retain Insert), set `ui.toggle_vk` to `115` in `vise-menu-settings.json`.

## What is disabled

The reviewed overlay allowlists the two mod pages and extension submenus, disables the trainer's per-frame processing, ignores persisted trainer preferences and row bindings, disables quick teleport/row hotkeys and developer commands, and prevents trainer restoration writes at shutdown. Bundled example installation and starter script creation are not offered. Some unreachable upstream trainer implementation remains in source/the compiled plugin; this is a restricted runtime, not a from-scratch renderer.

This does not inspect or restrict third-party scripts, other ASIs, VicePatch, or the VISE core. A mod can deliberately change gameplay. Menu input suppression is limited to while the menu is open.

## Installation (after a successful build)

1. Close VODKA and the game; back up saves and your original `plugins/vise-menu.asi` outside the plugins directory.
2. Download **vise-menu.asi** from [Releases](https://github.com/daanvb/VISE-Mods-Only/releases) (prereleases) or the successful [Actions](https://github.com/daanvb/VISE-Mods-Only/actions) run's artifact. Check `build-info.txt` for the upstream commit and checksum.
3. Replace only the existing menu ASI in your VODKA plugins directory; keep VISE and `vise-luau.asi` enabled. Keep third-party plugins and scripts you actually want.
4. Enable the menu in VODKA, start the game, and open it using the normal menu key/controller combo. Confirm the two intended entries and that prior trainer shortcuts no longer do anything. Restore the original ASI if the game or your mods fail to behave as expected.

Updates to VODKA/VISE may replace the ASI; check afterwards.

## Optional matched runtime bundle

The standalone **vise-menu.asi** remains available if you only want a mod menu update. Starting with the expanded builds, releases also include **VISE-Mods-Only-Runtime-windows-x64.zip**, compiled from the same exact reviewed upstream revision.

- `runtime/`: updated VISE Core, ViceHook compatibility DLL, Luau runtime, the restricted menu, matching native profiles, shared Luau modules and official locale packs.
- `optional/plugins/`: VFS, mouse/keyboard and texture-loader fixes, only for plugins you already use.
- `optional/loader/`: VISE's own XInput proxy, for an existing compatible VISE proxy installation only.

Extract the ZIP into a staging folder first. Back up your current VISE files and saves and replace the matched runtime components together, preserving your configuration, custom scripts and existing proxy chain. Merge profiles, language packs and shared modules selectively. Do not enable optional plugins just because they are available. Each archive has a file-level SHA-256 manifest and an installation README.

The runtime bundle intentionally excludes Kerosene, the console, example/auto-running scripts, launcher configuration, and any stock trainer binary. It does not include or change the separate VicePatch.dll. The upstream core and optional plugins retain their mod APIs; third-party mods can change game behavior when they use those APIs. No automatic installation is performed.

## Upstream tracking

`upstream-main` is a clean, fast-forward-only mirror of upstream's actual default branch, `main`. The fork's default `main` holds the reviewed overlay and automation, not a stock build. The workflow checks daily at 03:37 UTC and on demand. It builds the replacement menu and matched runtime from the exact current upstream commit with the reviewed overlay. The workflow runs selected offline menu, core, ViceHook, Luau, adapter and optional plugin regression tests before packaging and publishing a prerelease. Stock trainer behavior tests are intentionally not run against the restricted menu.

If the reviewed menu/runtime source, tests or build configuration changes upstream, the build fails closed and **no new binary is published** until the changes and overlay are reviewed. The mirror can still advance. See the Actions logs for review-required failures. This is intentional; automatically restoring trainer paths is worse than missing an update.

Developers: use a clean checkout of the audited upstream commit, then run `python mods-only/apply.py PATH_TO_UPSTREAM` from this fork. Configure and build the patched checkout using the workflow commands. Direct CMake builds of this fork are blocked to avoid accidentally building the stock trainer.

Original author and project license are retained. This project is not affiliated with Rockstar or the upstream maintainer.
