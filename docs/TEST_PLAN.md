# Test plan — Gladiators v0.2.4

## Automated asset / model validation

- [x] Source archive restored from its verified v0.2.2 archive hash.
- [x] v0.2.4 patch applied to a fresh extraction.
- [x] All six source Blockbench models and runtime JSON models match in element and face counts (CI check).
- [x] Runtime PNGs are byte-identical to original source PNGs (CI check).
- [x] Every runtime face UV matches the source UV normalized to Minecraft 0..16 (CI check).
- [x] Machete and Dragon Sword handles cross the item-model grip pivot Y=8 (CI check).
- [x] Bat, Machete, Spear and Sledgehammer retain the v0.2.2 held orientation.
- [x] Spear returns to its v0.2.2 geometry length and held scale; no extra 25% stretch.
- [x] Dragon Sword is lowered in first-/third-person.
- [x] Flame Sovereign's Blade held Y rotation is increased by 90 degrees; GUI/ground/fixed remain unchanged.
- [x] `python tools/validate_assets.py` passes locally on a fresh extracted project.

## Build and runtime

- [x] GitHub Actions PR #4 and main build #16 succeed with Java 17 / Gradle 8.5.
- [x] CI publishes `dist/Gladiators-latest.jar` after merge.
- [x] JAR reports version 0.2.4 and includes all six models/textures, both locale files and `BleedEffectHandler.class`.
- [ ] JAR loads in Minecraft 1.20.1 Forge 47.2.0 without registry/model warnings.
- [ ] Dedicated Forge server loads; single-player and multiplayer remain compatible.

## Visual checks to perform in-game

- [ ] Bat: matches the older pose that the user reported as correct; no clipping.
- [ ] Machete: cutting edge points forward toward the target.
- [ ] Dragon Sword: sits in the hand, slightly lower, and stays within the screen.
- [ ] Spear: points forward in a thrusting pose, remains fully visible and does not leave the screen.
- [ ] Sledgehammer: striking head points forward toward the target.
- [ ] Flame Sovereign's Blade: rotated to the right by 90 degrees in first-person and F5.
- [ ] Inspect right and left hands, first-person, F5, GUI, ground and item-frame views.

## Combat balance / abilities (unchanged from v0.2.2)

- [ ] Bat: 4.5 damage / 1.55 speed; strong knockback, low starter DPS.
- [ ] Machete: 5.2 damage / 2.10 speed; 22% bleed, 0.5 damage per second for 3 seconds.
- [ ] Dragon Sword: 7.0 damage / 1.65 speed; every third landed hit applies 0.75 bleed per second for 4 seconds.
- [ ] Bleed runs server-side, refreshes rather than stacking without limit, and works on mobs in multiplayer.
- [ ] Sledgehammer: 10.5 damage / 0.65 speed; 3.2 splash damage, 2.4 radius, brief Slowness; never hits players/allies.
- [ ] Spear: 5.8 damage / 0.90 speed; +2.2 entity reach; short Slowness.
- [ ] Flame Blade: 10.5 damage / 1.10 speed; burn, third-hit 3 AoE, finisher heal; Flame Wave 6 damage, 6 target cap, 16-second cooldown.
- [ ] Flame Wave cannot hit a mob more than once per cast, cannot hurt players/allies and cannot bypass cooldown.
- [ ] Sledgehammer secondary hits do not double-hit the primary target.

## Known limitations

- The validator checks model structure, UVs and the static transforms; it cannot prove the visual result in a running Minecraft client.
- Weapons use vanilla player arm swing animations; custom skeletal/GeckoLib animations remain future work.
- Wave director, Arena Wand, lobby, coins and shop are not implemented yet.
