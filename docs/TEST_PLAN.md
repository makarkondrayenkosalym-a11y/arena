# Test plan — Gladiators v0.2.6

## Automated asset / model validation

- [x] Source archive restored from its verified v0.2.2 archive hash.
- [x] v0.2.4, v0.2.5 and v0.2.6 patches applied in order to a fresh extraction.
- [x] All six source Blockbench models, runtime JSON models and texture files remain paired; original PNGs untouched.
- [x] All six UV sets remain within Minecraft's 0..16 UV range and match source UVs.
- [x] Machete and Dragon Sword handles remain within the hand-grip pivot range.
- [x] Machete, Dragon Sword and Flame Sovereign's Blade face straight forward with Y=0 and zero sideways Z roll in first-/third-person.
- [x] The three held blades have a small -12° X pitch.
- [x] Machete first-person X position is centred away from the right screen edge.
- [x] Dragon Sword is slightly lower in first-/third-person.
- [x] Flame Sovereign's Blade is slightly lower and shifted left/forward.
- [x] Sledgehammer, Bat and Spear are unchanged from v0.2.5.
- [x] GUI/ground/item-frame transforms are unchanged.
- [x] `python tools/validate_assets.py` passes locally on a fresh extracted project.

## Build and runtime

- [x] GitHub Actions PR #6 and main build succeed with Java 17 / Gradle 8.5.
- [x] CI publishes `dist/Gladiators-latest.jar` and `dist/Gladiators-6433e67.jar` after merge.
- [x] JAR reports version 0.2.6, contains all six models/textures and the required classes; size/hash recorded in HANDOFF.
- [ ] JAR loads in Minecraft 1.20.1 Forge 47.2.0 without registry/model warnings.
- [ ] Dedicated Forge server loads; single-player and multiplayer remain compatible.

## Visual checks to perform in-game

- [ ] Machete remains fully on-screen, centred, upright and slightly forward of the crosshair.
- [ ] Dragon Sword is upright, slightly lower and firmly in the hand.
- [ ] Flame Sovereign's Blade is upright and slightly forward, not leaning sideways.
- [ ] Sledgehammer still looks the same as the accepted v0.2.5 pose.
- [ ] Check first-person and F5 with both right and left hands.
- [ ] Check that none of the blades clips into the player or outside the screen.

## Combat balance / abilities (unchanged)

- [ ] Bat: 4.5 damage / 1.55 speed; strong knockback.
- [ ] Machete: 5.2 damage / 2.10 speed; 22% bleed, 0.5 damage per second for 3 seconds.
- [ ] Dragon Sword: 7.0 damage / 1.65 speed; every third landed hit applies 0.75 bleed per second for 4 seconds.
- [ ] Sledgehammer: 10.5 damage / 0.65 speed; 3.2 splash damage, 2.4 radius, brief Slowness; never hits players/allies.
- [ ] Spear: 5.8 damage / 0.90 speed; +2.2 entity reach; short Slowness.
- [ ] Flame Blade: 10.5 damage / 1.10 speed; burn, third-hit 3 AoE, finisher heal; Flame Wave 6 damage, 6 target cap, 16-second cooldown.

## Known limitations

- Static validation cannot prove the live held orientation or hand contact.
- Weapons use vanilla player arm swing animations; custom skeletal/GeckoLib animations remain future work.
- Wave director, Arena Wand, lobby, coins and shop are not implemented yet.
