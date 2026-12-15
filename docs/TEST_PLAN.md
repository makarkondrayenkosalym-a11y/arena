# Test plan — Gladiators v0.2.0

## Build and load
- [ ] GitHub Actions passes with Java 17, Gradle 8.5 and ForgeGradle 6.
- [ ] JAR loads in Minecraft 1.20.1 Forge 47.2.0 without registry/model warnings.
- [ ] Mod runs without any optional creature mods installed.

## Models
- [ ] All six items render in inventory, hotbar, GUI, ground/fixed, first-person and third-person display contexts.
- [ ] Check left- and right-hand display; no upside-down/reversed model.
- [ ] Verify runtime texture UV placement against user's original PNG.
- [ ] Inspect boss blade's four rotated cuboids and all thin/zero-thickness parts for missing faces.
- [ ] Confirm no runtime model coordinate exceeds vanilla item model bounds.

## Combat
- [ ] Sword #2: 8.0 final damage; Speed I is granted every fourth landed hit.
- [ ] Machete: 6.5 damage / 2.0 speed; 18% Poison I chance for 40 ticks.
- [ ] Sledgehammer: 13 damage / 0.55 speed; 5.2 splash damage within 2.65 blocks; players/allies excluded.
- [ ] Bat: strong knockback and impact feedback.
- [ ] Spear: +1.6 entity reach and Slowness I for 16 ticks.
- [ ] Flame Sovereign's Blade: 11 damage / 1.15 speed; 4-second fire; ember aura only while selected; third-hit burst; finisher heal; right-click wave range/damage/target cap/cooldown.
- [ ] Verify Flame Wave doesn't hit players/allies and doesn't hit one mob more than once.
- [ ] Verify the ability cooldown cannot be bypassed with rapid right-clicks.

## Multiplayer
- [ ] Two clients see consistent hit particles and sounds.
- [ ] Cooldowns and server-side hit results are synchronized.
- [ ] One player's weapon effects do not affect the other player's held weapon or player entity.

## Known limitation
The weapons currently use vanilla player arm swing animation plus custom effects. Individual skeletal/GeckoLib weapon animations are not included in v0.2.0.
