# Test plan — Gladiators v0.2.3

## Automated asset / model validation

- [x] Source archive restored from its verified v0.2.2 archive hash.
- [x] v0.2.3 patch applied to a fresh extraction.
- [x] All six source Blockbench models and runtime JSON models match in element and face counts.
- [x] Runtime PNGs are byte-identical to original source PNGs.
- [x] Every runtime face UV matches the source UV normalized to Minecraft 0..16.
- [x] Machete and Dragon Sword handles cross the item-model grip pivot Y=8.
- [x] Bat, Machete, Dragon Sword, Spear and Sledgehammer use reversed Y-yaw signs in held contexts.
- [x] Bat, Machete and Dragon Sword held Y translations were reduced.
- [x] Bat scale increased slightly in first-/third-person.
- [x] Spear geometry length now spans 35 model units around Y=8; held display scale increased.
- [x] Flame Sovereign's Blade display transforms are unchanged.
- [x] `python tools/validate_assets.py` passes locally on a fresh extracted project.

## Build and runtime

- [x] GitHub Actions PR #3 and main build #15 succeed with Java 17 / Gradle 8.5 / ForgeGradle.
- [x] CI publishes `dist/Gladiators-latest.jar` and `dist/Gladiators-7a92183.jar` after merge.
- [x] JAR reports version 0.2.3 and includes all six models/textures, both locale files and `BleedEffectHandler.class`.
- [ ] JAR loads in Minecraft 1.20.1 Forge 47.2.0 without registry/model warnings (not yet tested in a live client).
- [ ] Dedicated Forge server loads; single-player and multiplayer remain compatible.

## Visual checks to perform in-game

- [ ] Right hand: Machete, Dragon Sword, Spear and Hammer face outward toward the target.
- [ ] Left hand: corresponding models mirror correctly and also face outward.
- [ ] Bat: sits slightly lower, stays in the palm and is slightly larger.
- [ ] Machete and Dragon Sword: handles do not float out of the palm; both sit slightly lower.
- [ ] Sledgehammer: striking head faces away from the player.
- [ ] Spear: visibly longer, with the hand still gripping its shaft.
- [ ] Flame Sovereign's Blade remains unchanged from v0.2.2.
- [ ] Inspect first-person, F5, GUI, ground and item-frame views for clipping or off-centre presentation.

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

- Numerical asset/display assertions are green; actual in-game orientation and hand contact still require a live Minecraft screenshot/test.
- Weapons use vanilla player arm swing animations; custom skeletal/GeckoLib animations remain future work.
- Wave director, Arena Wand, lobby, coins and shop are not implemented yet.
