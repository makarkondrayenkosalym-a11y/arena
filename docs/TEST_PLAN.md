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
- [x] `python tools/validate_assets.py` passes locally and in CI.

## Build and archive checks

- [x] GitHub Actions build #12 (PR) and #13 (main) succeeded.
- [x] Source archive SHA-256 verified before extraction: `39c2862563c69c40b2fd0758495f5d226c819dcd386eb5ef090c9306ed6812ff`.
- [x] Forge build completed with Java 17 / Gradle 8.5.
- [x] CI artifact uploaded and published to `dist/Gladiators-latest.jar`.
- [x] JAR metadata reports v0.2.2; JAR includes all 6 item model JSONs, 6 item textures, both locale files and `BleedEffectHandler.class`.
- [x] Every UV value in all six JAR model JSONs stays within the 0..16 range.
- [x] Published JAR size 32,586 bytes; SHA-256 `f053f99340ce1aea84cb0d2b19e5a223a090b45ad6289612fa2b2ce75b9a970e`.

## Runtime / in-game checks still required

- [ ] JAR loads in a real Minecraft 1.20.1 Forge 47.2.0 client without registry/model warnings.
- [ ] Dedicated Forge server loads; single-player and multiplayer remain compatible.
- [ ] Machete: player's hand wraps around the grip, not the blade; first/third-person pose points outward.
- [ ] Bat: grip is held correctly, enlarged slightly, and appears a little farther forward.
- [ ] Dragon Sword: hilt/handle visible under the hand, blade turned outward.
- [ ] Sledgehammer: head faces outward rather than toward the player; held model is slightly larger.
- [ ] Spear: visibly long, not spoon-sized; player grips the shaft near its middle.
- [ ] Flame Sovereign's Blade: first-person size unchanged; visibly a little larger in F5.
- [ ] Inspect both hands, GUI, ground and item-frame views for clipping or off-centre presentation.
- [ ] Bleed runs server-side, refreshes rather than stacking without limit, and works on mobs in multiplayer.
- [ ] Bat remains a useful low-damage starter weapon; check weapon DPS through actual combat.
- [ ] Sledgehammer secondary hits do not double-hit the primary target and never hit players/allies.
- [ ] Flame Wave cannot hit a mob more than once per cast, cannot hurt players/allies and cannot bypass cooldown.

## Known limitations

- Visual hand pose values are tuned from model-space grip coordinates and display transforms, but have not yet been observed in a live Minecraft render.
- Weapons use vanilla player arm swing animations; custom skeletal/GeckoLib animations remain future work.
- Wave director, Arena Wand, lobby, coins and shop are not implemented yet.
