# Gladiators: Endless Arena

**Current milestone:** v0.2.3 — outward weapon direction and grip-height correction  
**Minecraft:** 1.20.1 · **Forge:** 47.2.0 · **Java:** 17

A standalone Forge mod with six custom 3D weapons. Arena selection, endless waves, lobby, personal coins and shop remain future milestones.

## v0.2.3 changes

- Reversed the previous held Y-yaw correction for Bat, Machete, Chinese Dragon Sword, Spear and Sledgehammer in first-/third-person and left-/right-hand contexts. The striking side is now oriented away from the wielder.
- Lowered Bat slightly and made it a little larger.
- Lowered Machete and Chinese Dragon Sword slightly so the handles sit closer to the hand.
- Lengthened the Spear a further 25% around the shaft grip point and increased its held scale.
- Left Flame Sovereign's Blade transforms untouched, as previously requested.
- No weapon damage values or ability timers changed from v0.2.2.

## Weapon balance (unchanged from v0.2.2)

| Weapon | Damage | Attack speed | Special |
|---|---:|---:|---|
| Bat (starter) | 4.5 | 1.55 | Strong knockback |
| Machete | 5.2 | 2.10 | 22% chance to bleed for 3 seconds |
| Chinese Dragon Sword | 7.0 | 1.65 | Every third landed hit bleeds for 4 seconds |
| Spear | 5.8 | 0.90 | +2.2 reach; brief Slowness |
| Sledgehammer | 10.5 | 0.65 | 3.2 splash damage, knockback and brief Slowness |
| Flame Sovereign's Blade | 10.5 | 1.10 | Fire, third-hit burst, finisher heal, Flame Wave (6 damage, 6 targets, 16-second cooldown) |

These are final attack attribute totals including vanilla base values. In-game combat and held poses still need user playtesting.

## Download

The current main-branch JAR is v0.2.2. The v0.2.3 JAR will replace `dist/Gladiators-latest.jar` after PR #3 is merged and the main-branch GitHub Actions build succeeds. Do not treat the current JAR as v0.2.3.

## Source and handoff

- [HANDOFF](docs/HANDOFF.md)
- [Weapon design and balances](docs/WEAPON_DESIGN.md)
- [Test plan](docs/TEST_PLAN.md)
- [Changelog](CHANGELOG.md)
- [Source restore instructions](source/README.md)
- [v0.2.3 patch script](patches/apply_v023_patch.py)

The restore scripts start with the unchanged v0.2.2 source archive, apply the v0.2.3 patch and run the asset validator. Original user-provided `.bbmodel` files and PNGs remain byte-for-byte unchanged. Item registry IDs are preserved.
