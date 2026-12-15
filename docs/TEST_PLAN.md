# Test plan — Gladiators v0.2.1

## v0.2.1 automated asset validation

- [x] All six source Blockbench models and runtime JSON models have matching cuboid/face counts.
- [x] Runtime PNGs are byte-identical to original user PNGs.
- [x] Every runtime face UV matches the source UV scaled by 16/texture width and 16/texture height.
- [x] All face UV values are within Minecraft's 0..16 model UV range.
- [x] Bat and Machete hand/GUI display scales increased.
- [x] Machete first-person Z cant inverted away from screen-left.
- [ ] v0.2.1 GitHub Actions Forge build green.
- [ ] Verify all changes visually inside a real Minecraft client.

## Automated build and archive checks

- [x] GitHub Actions run #3 passes with Temurin Java 17, Gradle 8.5 and ForgeGradle 6: https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49586781542
- [x] Build artifact uploaded and committed as `dist/Gladiators-latest.jar`.
- [x] JAR ZIP structure inspected: contains mod metadata, compiled classes, all six runtime model JSONs, six textures, Russian/English language files and pack metadata.
- [x] All six runtime model JSON files parse successfully.
- [x] All six runtime PNGs decode successfully.
- [x] Boss sword model JSON parses; boss sword PNG is present.
- [ ] JAR loads in a real Minecraft 1.20.1 Forge 47.2.0 client without registry/model warnings.
- [ ] Start a dedicated Forge server and verify the mod loads server-side.
- [ ] Mod runs without any optional creature mods installed.

## In-game model checks

- [ ] All six items render in inventory, hotbar, GUI, ground/fixed, first-person and third-person display contexts.
- [ ] Check left- and right-hand display; no upside-down/reversed model.
- [ ] Verify runtime texture UV placement against user's original PNG.
- [ ] Inspect boss blade's four rotated cuboids and all thin/zero-thickness parts for missing faces.
- [ ] Confirm no runtime model coordinate exceeds vanilla item model bounds.

## Combat checks

- [ ] Sword #2: 8.0 final damage; Speed I is granted every fourth landed hit.
- [ ] Machete: 6.5 damage / 2.0 speed; 18% Poison I chance for 40 ticks.
- [ ] Sledgehammer: 13 damage / 0.55 speed; 5.2 splash damage within 2.65 blocks; players/allies excluded.
- [ ] Bat: strong knockback and impact feedback.
- [ ] Spear: +1.6 entity reach and Slowness I for 16 ticks.
- [ ] Flame Sovereign's Blade: 11 damage / 1.15 speed; 4-second fire; ember aura only while selected; third-hit burst; finisher heal; right-click wave range/damage/target cap/cooldown.
- [ ] Verify Flame Wave doesn't hit players/allies and doesn't hit one mob more than once.
- [ ] Verify the ability cooldown cannot be bypassed with rapid right-clicks.
- [ ] Verify no unintended double damage between vanilla weapon hit and custom AoE effects.

## Multiplayer checks

- [ ] Two clients see consistent hit particles and sounds.
- [ ] Cooldowns and server-side hit results are synchronized.
- [ ] One player's weapon effects do not affect the other player's held weapon or player entity.
- [ ] Verify no player/allied friendly fire from secondary attacks.

## Known limitation

The weapons currently use vanilla player arm swing animation plus custom effects. Individual skeletal/GeckoLib weapon animations are not included in v0.2.0.

**Important:** compilation and archive validation are green, but no real Minecraft client/server play test has been performed yet. Do not mark the remaining in-game items complete until they are actually tested.

**Important:** asset validation is green, but no real Minecraft client/server play test has been performed for v0.2.1. Do not mark visual checks complete until tested in game.
