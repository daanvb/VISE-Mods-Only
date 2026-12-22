# Upstream review log

## 2026-12-22 — `be4342af189b7a4810bfb0515fce1eed509c7358`

Reviewed upstream changes since `55d46f99bba3b9fd47bdf99e0f54cf17b2fecd41` (15 commits).

- Compared the complete original function bodies targeted by the overlay in both revisions. All 13 matched exactly, including initialization, script ticks, profile loading, shutdown, page routing, developer exports and hotkey handling.
- Confirmed that the allowed Luau and extension page builders, extension-row construction, and menu state callbacks are unchanged.
- New vehicle cleaning and asynchronous ammo handling are confined to the disabled trainer's helpers, tick functions, and disallowed pages. The changed pause/quit registration is likewise not invoked by the restricted tick.
- Reviewed the shared image resolution implementation (read-only image discovery), the DX12 input-filter changes, and the SDK pause-entry flags. The new image resolver is linked through the upstream menu target. Added these source files and SDK header to the fail-closed list so future changes require review.
- Upstream test and menu CMake changes were inspected. The workflow will build the replacement menu and run the offline plugin smoke test before publishing any artifact. Offline tests are not an in-game guarantee.

No changes to the existing mods-only replacement bodies. The local game installation is not updated by this workflow.
