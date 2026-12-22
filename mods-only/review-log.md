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
