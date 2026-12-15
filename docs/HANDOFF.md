# HANDOFF — Gladiators: Endless Arena

Read this document plus WEAPON_DESIGN.md and TEST_PLAN.md before changing the project. This is the continuation contract for another ChatGPT/AI/developer. Do not ask the user to repeat the decisions below.

## Repository / technical baseline

- GitHub: https://github.com/makarkondrayenkosalym-a11y/arena
- Default branch: main
- Current version: 0.2.2
- Minecraft 1.20.1 / Forge 47.2.0 / Java 17
- Mod ID: gladiators
- Java package: com.makarkondrayenkosalym.gladiators
- Current milestone: weapon foundation only; this is not yet a complete arena/waves mod.
- Latest built JAR on main is still v0.2.1 until the v0.2.2 PR passes CI and is merged. Do not direct the user to the old JAR as v0.2.2.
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

## Previous weapons in v0.2.1 (historical baseline)

| Item | Final damage | Attack speed | Durability | Special behavior |
|---|---:|---:|---:|---|
| Sword #2 | 8.0 | 1.60 | 1,500 | Every fourth hit grants Speed I for 2 seconds. |
| Machete | 6.5 | 2.00 | 520 | 18% chance for Poison I for 2 seconds. |
| Sledgehammer | 13.0 | 0.55 | 720 | 5.2 splash damage within 2.65 blocks of main target; excludes players/allies. |
| Bat | 7.5 | 1.25 | 360 | Strong knockback and dust feedback. |
| Spear | 5.25 | 0.85 | 600 | +1.6 entity reach; Slowness I for 16 ticks. |
| Flame Sovereign's Blade | 11.0 | 1.15 | 3,200 | Held ember aura; on-hit burn 4 s; every third hit 4 AoE damage within 2.8 blocks; finisher heals 1 HP; right-click Flame Wave deals 7 damage up to 8 blocks to at most 8 targets; 14 s cooldown. |

Damage/speed values are final player attribute totals including vanilla base values. Boss sword ability and secondary AoE skip other players and allied entities. All custom damage runs on the logical server; particles and sounds are sent to clients.

## Current v0.2.2 weapon balance

Damage and attack speed are final player attribute totals including vanilla base values.

| Item | Damage | Attack speed | Durability | Special behavior |
|---|---:|---:|---:|---|
| Bat | 4.5 | 1.55 | 300 | Starter weapon; strong knockback and dust feedback. |
| Machete | 5.2 | 2.10 | 500 | 22% chance to apply bleed for 60 ticks, 0.5 damage each second. |
| Chinese Dragon Sword | 7.0 | 1.65 | 1,400 | Every third landed hit applies bleed for 80 ticks, 0.75 damage each second. Registry ID remains `sword2`. |
| Spear | 5.8 | 0.90 | 650 | +2.2 entity reach; Slowness I for 24 ticks. |
| Sledgehammer | 10.5 | 0.65 | 800 | Main hit plus 3.2 splash damage within 2.4 blocks; secondary mobs get knockback and Slowness for 30 ticks. Players/allies excluded. |
| Flame Sovereign's Blade | 10.5 | 1.10 | 3,200 | 4-second burn; every third hit 3 AoE damage within 2.5 blocks; finisher heals 1 HP; Flame Wave deals 6 damage up to 8 blocks to at most 6 mobs; 16-second cooldown. |

## v0.2.2 held model placement

- Machete: runtime geometry shifted +6 model units along Y; its handle crosses the item-model grip pivot at Y=8.
- Chinese Dragon Sword: geometry shifted +7.2 Y; hilt/handle is brought to the grip pivot. Display name is “Китайский меч «Меч Дракона»” / “Chinese Dragon Sword”; registry ID `sword2` remains unchanged.
- Bat: runtime geometry shifted +3.5 Y; larger in hand and moved slightly forward.
- Sledgehammer: enlarged in hand and yawed outward so its striking head faces away from the player.
- Spear: geometry lengthened by 1.75× around the grip point; reach bonus increased to +2.2.
- Flame Sovereign's Blade: first-person size remains unchanged; F5/third-person size increased to 0.92.

These hand positions are geometry- and transform-based first-pass values; they have not been verified in a live Minecraft render. Ask the user to test both first-person and F5 before claiming a perfect pose.

## v0.2.2 abilities

- Machete: chance-based bleeding (22%, 60 ticks, 0.5 damage per second).
- Dragon Sword: every third landed hit applies stronger bleeding (80 ticks, 0.75 damage per second).
- Bleeding is applied on the server and refreshes rather than adding an unlimited stack of DoT effects.
- Sledgehammer: secondary splash, knockback and brief Slowness to non-player, non-allied mobs around the primary target; no block damage.
- Bat: intentionally low starter damage, with strong knockback as its identity.
- Flame Wave: 6 damage, 8-block range, maximum 6 targets and 16-second cooldown.

## Build and verification status

**v0.2.2 source and assets are prepared; GitHub Actions build is pending.**

- Minecraft 1.20.1 / Forge 47.2.0 / Java 17.
- Local asset validator passed for all six model/texture pairs, grip-pivot checks and display transform checks.
- Source archive: `Gladiators-Source-v0.2.2.tar.xz`.
- Archive SHA-256: `39c2862563c69c40b2fd0758495f5d226c819dcd386eb5ef090c9306ed6812ff`.
- The archive is represented in GitHub as 13 base64 segments (aa, ab, ab1–ab5, ac–ah); each segment was byte-verified against its local Git blob.
- GitHub Actions is configured to verify the archive checksum, restore the project, run `tools/validate_assets.py`, and then build with Java 17 / Gradle 8.5.
- The previous v0.2.1 CI build is green, but it does not verify v0.2.2.
- **No v0.2.2 JAR is claimed yet.** Do not provide or label the v0.2.1 JAR as v0.2.2.
- No live Minecraft client/server test has been performed. Visual hand poses, rendering, bleed gameplay and multiplayer still need in-game verification.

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


## v0.2.1 UV correction — historical

- The previous exporter copied Blockbench UV pixel values directly. Minecraft item JSON UVs always use a 0..16 square regardless of PNG resolution; 32×32 atlases therefore needed their UV edges scaled by 16/texture width and 16/texture height.
- Rebuilt all six runtime model UVs from their original Blockbench face data. Original PNGs were preserved byte-for-byte; no repaint/resizing.
- Enlarged Bat and Machete display transforms. Machete first-person Z cant changed from +25° to -25°, third-person cant tuned to -25°.
- Updated tools/convert_blockbench_item.py for correct UV normalization and added tools/validate_assets.py. Run `python tools/validate_assets.py`; all six source/runtime model pairs pass.
- No Java combat stats, weapon abilities, or damage logic changed.
- v0.2.1 CI build is green on main (run #8). In-game rendering still needs verification. Compile green is not the same as visual runtime testing.


## v0.2.2 implementation files

- `src/main/java/com/makarkondrayenkosalym/gladiators/item/GladiatorWeaponItem.java`: weapon attributes and abilities.
- `src/main/java/com/makarkondrayenkosalym/gladiators/item/BleedEffectHandler.java`: server-authoritative bleeding tick handler.
- `src/main/java/com/makarkondrayenkosalym/gladiators/registry/ModItems.java`: stable registry IDs.
- `src/main/resources/assets/gladiators/models/item/*.json`: geometry, grip pivots and per-context display transforms.
- `src/main/resources/assets/gladiators/lang/ru_ru.json` and `en_us.json`: Chinese Dragon Sword name and ability tooltips.
