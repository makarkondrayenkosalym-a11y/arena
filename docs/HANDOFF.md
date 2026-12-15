# HANDOFF — Gladiators: Endless Arena

Read this document plus WEAPON_DESIGN.md and TEST_PLAN.md before changing the project. This is the continuation contract for another ChatGPT/AI/developer. Do not ask the user to repeat the decisions below.

## Repository / technical baseline

- GitHub: https://github.com/makarkondrayenkosalym-a11y/arena
- Default branch: main
- Current version: 0.2.1
- Minecraft 1.20.1 / Forge 47.2.0 / Java 17
- Mod ID: gladiators
- Java package: com.makarkondrayenkosalym.gladiators
- Current milestone: weapon foundation only; this is not yet a complete arena/waves mod.
- Latest built JAR: `dist/Gladiators-latest.jar`
- v0.2.1 merge commit: `618d822e2e621b494c0d79cafb8154124b3b4893`
- JAR publish commit: `b1d40f45a62c112d7ec02216650ac3ba8bc7213e`

## Decisions confirmed by the user

- Theme: mixed historical gladiator arena + fantasy.
- Planned optional mob integrations: Alex's Mobs, Born in Chaos, Mowzie's Mobs, L_Ender's Cataclysm. These must be optional dependencies; absence of one must not crash the mod. Only explicitly whitelisted entity types may be selected for waves; do not automatically spawn every mob from those mods.
- Mode: server-first multiplayer, also compatible with single player.
- Waves: endless.
- Shop: between waves, opened with a key.
- Economy: each player has personal coins.
- Death: player becomes spectator and returns with the next wave.
- Destruction: only bosses may break a limited/configurable safe set of blocks; ordinary mobs do not grief.
- Match start: either admin command or self-ready lobby flow.
- Arena selection: custom wand, left-click first corner and right-click second corner; persist region to world; particle visualization; separate lobby, multiple mob spawn points, shop and spectator location.
- Weapon theme: all requested options — medieval/historical, fantasy/magic and modern firearms. The present weapon package covers melee/fantasy only.

## User-provided weapon model inventory

Keep all original Blockbench files and textures byte-for-byte unchanged in docs/models/source:

1. mech2.bbmodel + china.png → Sword #2 (item ID sword2).
2. ma4ete.bbmodel + ma4ete.png → Machete (machete).
3. kyvalda.bbmodel + kyvalda.png → Sledgehammer (sledgehammer).
4. bita.bbmodel + bita.png → Bat (bat).
5. kope.bbmodel + kope.png → Spear (spear).
6. mechboss.bbmodel + mechboss.png → Flame Sovereign's Blade (flame_boss_sword).

The sixth pair was uploaded 2026-12-15. The separate mechboss.png is byte-identical to the embedded PNG in the Blockbench file; SHA-256: 5c4d0e1c78e9c3020a284c3949714091c08cda706b53f31de55d3329225d6c29.

Runtime JSON model/texture files live under src/main/resources/assets/gladiators/. The helper tools/convert_blockbench_item.py converts simple cuboids and single-axis rotations while preserving per-face UVs. Keep source originals unchanged. The new boss sword model has 17 cuboids, including four single-axis rotated elements, scaled to fit vanilla item-model coordinates.

## Current weapons in v0.2.1

| Item | Final damage | Attack speed | Durability | Special behavior |
|---|---:|---:|---:|---|
| Sword #2 | 8.0 | 1.60 | 1,500 | Every fourth hit grants Speed I for 2 seconds. |
| Machete | 6.5 | 2.00 | 520 | 18% chance for Poison I for 2 seconds. |
| Sledgehammer | 13.0 | 0.55 | 720 | 5.2 splash damage within 2.65 blocks of main target; excludes players/allies. |
| Bat | 7.5 | 1.25 | 360 | Strong knockback and dust feedback. |
| Spear | 5.25 | 0.85 | 600 | +1.6 entity reach; Slowness I for 16 ticks. |
| Flame Sovereign's Blade | 11.0 | 1.15 | 3,200 | Held ember aura; on-hit burn 4 s; every third hit 4 AoE damage within 2.8 blocks; finisher heals 1 HP; right-click Flame Wave deals 7 damage up to 8 blocks to at most 8 targets; 14 s cooldown. |

Damage/speed values are final player attribute totals including vanilla base values. Boss sword ability and secondary AoE skip other players and allied entities. All custom damage runs on the logical server; particles and sounds are sent to clients.

## Build and verification status

**GitHub Actions run #8 on main succeeded.** https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49595038363

- Pull request #1 was merged: https://github.com/makarkondrayenkosalym-a11y/arena/pull/1
- Archive restore and SHA-256 verification: success.
- Asset validator: success for all 6 source/runtime model pairs and original PNGs.
- Java 17 setup: success.
- Gradle 8.5 setup: success.
- ForgeGradle build: success.
- Workflow artifact upload: success.
- JAR publication to `dist/`: success.
- Current JAR: `dist/Gladiators-latest.jar` and `dist/Gladiators-618d822.jar`.
- JAR size: 30,036 bytes.
- JAR SHA-256: `c0188e230e3b16c0e2f74db3145d6f7afcd27467945c974f11b7fc99c2b75fba`.
- Archive source SHA-256: `b522e575ba913dde86a6716016a2a085a435aeba580d13464132fa293c9d5d03`.
- JAR metadata reports mod version 0.2.1. JAR includes all 6 item model JSONs, all 6 item textures, `en_us.json`, `ru_ru.json`, `mods.toml`, and `pack.mcmeta`.
- All model JSONs parse, and all face UV values are in Minecraft's 0..16 model UV range.
- **Not yet runtime-tested in a Minecraft client or multiplayer server.** Compilation and asset validation are verified; actual inventory/hand rendering, player-side held orientation and combat effects still need in-game testing. Never describe these as game-tested yet.

GitHub publishes:
- `dist/Gladiators-latest.jar`
- `dist/Gladiators-618d822.jar`

## GitHub Actions behavior

The repository workflow unpacks the source archive, verifies its SHA-256, runs `tools/validate_assets.py`, builds with Temurin Java 17 and Gradle 8.5, uploads a workflow artifact, and commits dist/Gladiators-latest.jar (plus a short-SHA copy) to main after a successful push. The workflow ignores dist/** pushes to avoid an infinite loop.

## Next milestones

1. Test the six models in inventory, hotbar, GUI, ground, fixed, first-person and third-person, both hands. Adjust display transforms only after inspecting the actual game render.
2. Test combat balance and multiplayer synchronization; verify no duplicate hits from Flame Wave and no player/allied friendly fire.
3. Implement Arena Wand region selection with saved world data.
4. Add lobby, ready state, spawn points, shop and spectator locations.
5. Implement endless wave director, intermission, personal coins, shop keybind, spectator-on-death and respawn next wave.
6. Add optional integrations for the four user-selected mob mods, with a whitelist and graceful absence handling.
7. Add pricing, recipes and economy only after a separate balancing discussion.
8. Add boss encounters/rewards, more user models, records/achievements and optional custom skeletal animations.

## Development rules

- Continue version numbering; do not reset to 0.1.0.
- Do not replace/reformat user's original Blockbench models or textures.
- Work on feature branches; do not force-push or rewrite main.
- Optional mob mods must not become hard dependencies.
- Server-authoritative for waves, personal coins, damage and abilities.
- Every handoff must state version, branch, commit/PR, changed files, build result, artifact path, runtime test status and remaining tasks.


## v0.2.1 correction — 2026-12-15 (merged and CI-built)

- The previous exporter copied Blockbench UV pixel values directly. Minecraft item JSON UVs always use a 0..16 square regardless of PNG resolution; 32×32 atlases therefore needed their UV edges scaled by 16/texture width and 16/texture height.
- Rebuilt all six runtime model UVs from their original Blockbench face data. Original PNGs were preserved byte-for-byte; no repaint/resizing.
- Enlarged Bat and Machete display transforms. Machete first-person Z cant changed from +25° to -25°, third-person cant tuned to -25°.
- Updated tools/convert_blockbench_item.py for correct UV normalization and added tools/validate_assets.py. Run `python tools/validate_assets.py`; all six source/runtime model pairs pass.
- No Java combat stats, weapon abilities, or damage logic changed.
- v0.2.1 CI build is green on main (run #8). In-game rendering still needs verification. Compile green is not the same as visual runtime testing.
