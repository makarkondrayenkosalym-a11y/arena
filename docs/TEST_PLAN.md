# Test plan — Gladiators v0.2.2

## Automated asset / model validation

- [x] All six source Blockbench models and runtime JSON models match in element and face counts.
- [x] Runtime PNGs are byte-identical to original source PNGs.
- [x] Each runtime face UV matches the source UV normalized to Minecraft 0..16.
- [x] All face UVs remain inside the valid 0..16 square.
- [x] Machete and Dragon Sword handle geometry crosses the model-space grip pivot Y=8.
- [x] Bat first-person scale and forward translation meet expectations.
- [x] Spear runtime geometry has at least 27 model units of length and remains centred on the grip.
- [x] Boss Blade first-person scale remains 0.68; F5 scale is 0.92.
- [x] `python tools/validate_assets.py` passes locally.

## Build and runtime

- [ ] GitHub Actions builds v0.2.2 with Java 17 / Gradle 8.5 / ForgeGradle.
- [ ] CI publishes `dist/Gladiators-latest.jar`.
- [ ] JAR reports mod version 0.2.2 and includes all six models/textures and both locale files.
- [ ] JAR loads in Minecraft 1.20.1 Forge 47.2.0 without registry/model warnings.
- [ ] Dedicated Forge server loads; single-player and multiplayer remain compatible.

## Visual checks to perform in-game

- [ ] Machete: player's hand wraps around the grip, not the blade; first/third-person pose points outward.
- [ ] Bat: grip is held correctly, enlarged slightly, and appears a little farther forward.
- [ ] Dragon Sword: hilt/handle visible under the hand, blade turned outward.
- [ ] Sledgehammer: head faces outward rather than toward the player; held model is slightly larger.
- [ ] Spear: visibly long, not spoon-sized; player grips the shaft near its middle.
- [ ] Flame Sovereign's Blade: first-person size unchanged; visibly a little larger in F5.
- [ ] Inspect both hands, GUI, ground and item-frame views for clipping or off-centre presentation.

## Combat balance / abilities

- [ ] Bat: 4.5 damage / 1.55 speed; strong knockback makes it useful as starter gear without too much DPS.
- [ ] Machete: 5.2 damage / 2.10 speed; 22% bleed, 0.5 damage per second for 3 seconds.
- [ ] Dragon Sword: 7.0 damage / 1.65 speed; every third landed hit applies 0.75 bleed per second for 4 seconds.
- [ ] Bleed runs server-side, refreshes rather than stacking without limit, and works on mobs in multiplayer.
- [ ] Sledgehammer: 10.5 damage / 0.65 speed; 3.2 splash damage, 2.4 radius, brief Slowness; never hits players/allies.
- [ ] Spear: 5.8 damage / 0.90 speed; +2.2 entity reach; short Slowness effect.
- [ ] Flame Blade: 10.5 damage / 1.10 speed; burn, third-hit 3 AoE, finisher heal; Flame Wave 6 damage, 6 target cap, 16-second cooldown.
- [ ] Flame Wave cannot hit a mob more than once per cast, cannot hurt players/allies and cannot bypass cooldown.
- [ ] Sledgehammer secondary hits do not double-hit the primary target.

## Known limitations

- Visual hand pose values are tuned from model-space grip coordinates and display transforms, but have not yet been observed in a live Minecraft render.
- Weapons use vanilla player arm swing animations; custom skeletal/GeckoLib animations remain future work.
- Wave director, Arena Wand, lobby, coins and shop are not implemented yet.
