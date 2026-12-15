# Test plan — Gladiators v0.2.5

## Automated asset / model validation

- [x] Source archive restored from its verified v0.2.2 archive hash.
- [x] v0.2.4 baseline patch applied.
- [x] v0.2.5 held-pose patch applied to a fresh extraction.
- [x] Source Blockbench models and PNGs remain unchanged.
- [x] All source/runtime model UV, geometry and grip-pivot checks pass under CI.
- [x] Dragon Sword and Machete receive the separate 180° held yaw reversal.
- [x] Sledgehammer receives the small mirrored 8° yaw nudge and forward translation.
- [x] Bat is lower and farther forward without a yaw/scale change.
- [x] Spear span is 33.04 model units around Y=8; held scale 0.98 FP / 1.02 TP.
- [x] Flame Sovereign's Blade gets another 180° held yaw reversal and left/down/forward translation.
- [x] Non-held GUI/ground/fixed transforms remain unchanged.
- [x] `python tools/validate_assets.py` passes on a fresh extracted project.

## Build and runtime

- [x] GitHub Actions PR #5 and main build succeed with Java 17 / Gradle 8.5.
- [x] CI publishes `dist/Gladiators-latest.jar` after merge.
- [x] JAR reports version 0.2.5 and contains all six models/textures and the required classes. and includes all six models/textures, both locale files and `BleedEffectHandler.class`.
- [ ] JAR loads in Minecraft 1.20.1 Forge 47.2.0 without registry/model warnings.
- [ ] Dedicated Forge server loads; single-player and multiplayer remain compatible.

## Visual checks to perform in-game

- [ ] Dragon Sword blade faces forward away from the player; grip stays in hand and slightly lower/forward.
- [ ] Machete cutting edge faces forward toward the target; no clipping.
- [ ] Sledgehammer is slightly more right-turned and pushed forward.
- [ ] Bat sits slightly lower and forward.
- [ ] Spear is visibly larger than v0.2.4 but remains fully in view, with hand gripping its shaft.
- [ ] Flame Sovereign's Blade blade faces outward, sits slightly left/down and does not point back into the player.
- [ ] Inspect right and left hands, first-person, F5, GUI, ground and item-frame views.

## Combat balance / abilities (unchanged)

- [ ] Bat: 4.5 damage / 1.55 speed; strong knockback.
- [ ] Machete: 5.2 damage / 2.10 speed; 22% bleed, 0.5 damage per second for 3 seconds.
- [ ] Dragon Sword: 7.0 damage / 1.65 speed; every third landed hit applies 0.75 bleed per second for 4 seconds.
- [ ] Bleed runs server-side, refreshes rather than stacking without limit, and works on mobs in multiplayer.
- [ ] Sledgehammer: 10.5 damage / 0.65 speed; 3.2 splash damage, 2.4 radius, brief Slowness; never hits players/allies.
- [ ] Spear: 5.8 damage / 0.90 speed; +2.2 entity reach; short Slowness.
- [ ] Flame Blade: 10.5 damage / 1.10 speed; burn, third-hit 3 AoE, finisher heal; Flame Wave 6 damage, 6 target cap, 16-second cooldown.

## Known limitations

- Static validation cannot prove the live held orientation or hand contact.
- Weapons use vanilla player arm swing animations; custom skeletal/GeckoLib animations remain future work.
- Wave director, Arena Wand, lobby, coins and shop are not implemented yet.
