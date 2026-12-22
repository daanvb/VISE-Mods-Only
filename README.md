# VISE Mods Only

Unofficial, MIT-licensed fork of [letilav0/VISE](https://github.com/letilav0/VISE) for using the in-game menu to manage third-party mods without built-in trainer features.

**Experimental: first Windows build and in-game validation required.** Do not install a stock trainer binary from upstream expecting mods-only behavior.

## What is enabled

- Luau Scripts: enable, disable and hot-reload installed scripts.
- Extensions & Custom Menus: native extension API and Luau JSON menu bridge (for mods such as Living Leonida Traffic).
- Existing menu toggle key/controller and ordinary menu input capture.

## What is disabled

The reviewed overlay allowlists the two mod pages and extension submenus, disables the trainer's per-frame processing, ignores persisted trainer preferences and row bindings, disables quick teleport/row hotkeys and developer commands, and prevents trainer restoration writes at shutdown. Bundled example installation and starter script creation are not offered. Some unreachable upstream trainer implementation remains in source/the compiled plugin; this is a restricted runtime, not a from-scratch renderer.

This does not inspect or restrict third-party scripts, other ASIs, VicePatch, or the VISE core. A mod can deliberately change gameplay. Menu input suppression is limited to while the menu is open.

## Installation (after a successful build)

1. Close VODKA and the game; back up saves and your original `plugins/vise-menu.asi` outside the plugins directory.
2. Download **vise-menu.asi** from [Releases](https://github.com/daanvb/VISE-Mods-Only/releases) (prereleases) or the successful [Actions](https://github.com/daanvb/VISE-Mods-Only/actions) run's artifact. Check `build-info.txt` for the upstream commit and checksum.
3. Replace only the existing menu ASI in your VODKA plugins directory; keep VISE and `vise-luau.asi` enabled. Keep third-party plugins and scripts you actually want.
4. Enable the menu in VODKA, start the game, and open it using the normal menu key/controller combo. Confirm the two intended entries and that prior trainer shortcuts no longer do anything. Restore the original ASI if the game or your mods fail to behave as expected.

Updates to VODKA/VISE may replace the ASI; check afterwards.

## Upstream tracking

`upstream-main` is a clean, fast-forward-only mirror of upstream's actual default branch, `main`. The fork's default `main` holds the reviewed overlay and automation, not a stock build. The workflow checks daily at 03:37 UTC and on demand. It builds only the replacement menu from the exact current upstream commit with the reviewed overlay, runs the Windows offline plugin smoke test, and publishes a prerelease on success.

If the menu source, tests or menu build configuration changes upstream, the build fails closed and **no new binary is published** until the changes and overlay are reviewed. The mirror can still advance. See the Actions logs for review-required failures. This is intentional; automatically restoring trainer paths is worse than missing an update.

Developers: use a clean checkout of the audited upstream commit, then run `python mods-only/apply.py PATH_TO_UPSTREAM` from this fork. Configure and build the patched checkout using the workflow commands. Direct CMake builds of this fork are blocked to avoid accidentally building the stock trainer.

Original author and project license are retained. This project is not affiliated with Rockstar or the upstream maintainer.
