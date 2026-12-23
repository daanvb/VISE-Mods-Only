# Upstream review log

## 2026-12-22 — `be4342af189b7a4810bfb0515fce1eed509c7358`

Reviewed upstream changes since `55d46f99bba3b9fd47bdf99e0f54cf17b2fecd41` (15 commits).

- Compared the complete original function bodies targeted by the overlay in both revisions. All 13 matched exactly, including initialization, script ticks, profile loading, shutdown, page routing, developer exports and hotkey handling.
- Confirmed that the allowed Luau and extension page builders, extension-row construction, and menu state callbacks are unchanged.
- New vehicle cleaning and asynchronous ammo handling are confined to the disabled trainer's helpers, tick functions, and disallowed pages. The changed pause/quit registration is likewise not invoked by the restricted tick.
- Reviewed the shared image resolution implementation (read-only image discovery), the DX12 input-filter changes, and the SDK pause-entry flags. The new image resolver is linked through the upstream menu target. Added these source files and SDK header to the fail-closed list so future changes require review.
- Upstream test and menu CMake changes were inspected. The workflow will build the replacement menu and run the offline plugin smoke test before publishing any artifact. Offline tests are not an in-game guarantee.

No changes to the existing mods-only replacement bodies. The local game installation is not updated by this workflow.

## 2026-12-22 — `e2be5719e09899f7df872471138f2a2a08b03884`

Expanded the release scope at the user's request to include an optional stock modding-runtime bundle, with the same restricted menu as the standalone asset.

- The previously reviewed menu source, menu tests, menu CMake, shared image resolver, DX12 overlay and SDK ABI header hashes are identical to the last reviewed revision. No replacement body changes or new trainer entry points.
- Reviewed the upstream change list since `be4342af189b7a4810bfb0515fce1eed509c7358`: native SMS open, phone badge API, thread-suspension reliability, ViceHook 0.29.2 input/compatibility fixes, save-blob handling, and texture base-mip residency. These mostly belong to upstream runtime components, not the menu alone.
- The package copies only explicit stock modding runtime binaries, native profiles, shared libraries and locale files. Kerosene, console, game-derived atlases, example scripts, stock trainer and launcher settings are excluded; optional loader and plugins are isolated.
- Extended the fail-closed review baseline to the runtime component trees, build configuration, profiles and shared libraries. This is a change-detection baseline, not a claim that all stock runtime code was audited for in-game side effects. Future changes require review, and selected offline tests must pass before publication.
- Tested the package assembler using a synthetic file layout: the standalone menu matches the ZIP entry, all manifest checksums match, excluded components are absent, and a malformed PE file is rejected. Actual Windows CI and in-game testing remain pending.

The stock upstream runtime exposes mod APIs that can affect gameplay when called. Only the built-in menu trainer runtime is restricted. No local installation is authorized by build maintenance.

## 2026-12-23 — `a6c45715c1d83e94e8ef2226951ce5056f7d90d7`

Reviewed the 17 upstream commits after `e2be5719e09899f7df872471138f2a2a08b03884` (VISE 0.9.8, ViceHook 0.30.0).

- Compared complete original bodies of all 13 restricted entry points. Only `Trainer::load_settings` changed upstream (locale warning logging). Ported that warning logging into the restricted UI-only loader; the trainer settings, hotkeys, HUDs, gameplay ticks, spawn/teleport, developer actions, and other restricted entry points remain disabled. The extension and Luau page/callback bodies are unmodified upstream. The larger locale JSON limit and safe read checks are retained.
- Inspected the added animation-scene API and core pin/lease handling. Scene creation, binding, playback and mutations require a requesting plugin and script context; the periodic collector only releases previously acquired handles. Phone reminder snapshots are read-only. No scene or spawner is run by the built-in restricted menu. Reviewed the appended ViceHook bridge ABI and exports, memory texture snapshots/canvas fallback and click-through window rendering: they handle plugin draw commands, honor the existing overlay setting, and use a foreground game-owned window when DX12 callbacks are unavailable.
- Inspected phone SMS handoff and pause-close API, map destination listing, pause sidebar/backdrop and plugin-entry lifecycle. SMS handoff requires a live mod SMS/conversation and phone opening, pause-close is an explicit API request, and native-quit remains top-level only when a third-party NativeQuit plugin registers itself (not included). Startup title matching changes are part of the existing opt-in QoL worker; `auto_skip_intro` and `hide_cursor` default to false. No new automatic trainer feature found in the changed runtime paths. Live UI behavior and third-party mods still require actual game testing.
- Reviewed updated compatibility, pause menu, phone, frame generation, overlay and locale tests. Added ViceHook 0.30.0 target (the existing test regex selects it), portable menu tests, offline pause-menu ABI, frame-generation and DX12-overlay regressions to CI. Added the host-test tree to the guard baseline for future review. Packaging allowlist unchanged.
- Updated only the changed audited objects after comparing the upstream diff; all existing other guard hashes match. Verified the exact unique function substitutions against the new source. Full Windows build, tests and publication are gated by CI; local game installation remains unchanged.
