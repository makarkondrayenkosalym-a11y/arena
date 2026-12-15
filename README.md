# Gladiators: Endless Arena

**Current milestone:** v0.2.3 — outward weapon direction and grip-height correction  
**Minecraft:** 1.20.1 · **Forge:** 47.2.0 · **Java:** 17

A standalone Forge mod with six custom 3D weapons. Arena selection, endless waves, lobby, personal coins and shop remain future milestones.

## Download

- **[Download Gladiators-latest.jar](dist/Gladiators-latest.jar)** — v0.2.3, published from successful main-branch CI build #15.
- [Source restore instructions](source/README.md) — restores the v0.2.2 archive, applies the v0.2.3 pose patch and runs the asset validator.

## v0.2.3 changes

- Reversed the previous held Y-yaw correction for Bat, Machete, Chinese Dragon Sword, Spear and Sledgehammer in first-/third-person and left-/right-hand contexts. The striking side is oriented away from the wielder.
- Lowered Bat slightly and made it a little larger.
- Lowered Machete and Chinese Dragon Sword slightly so the handles sit closer to the hand.
- Lengthened the Spear a further 25% around the shaft grip point and increased its held scale.
- Left Flame Sovereign's Blade transforms untouched, as previously requested.
- No weapon damage values or ability timings changed from v0.2.2.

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

## Verification

- [GitHub Actions build #15](https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49605354023) succeeded on `main`.
- [PR #3](https://github.com/makarkondrayenkosalym-a11y/arena/pull/3) merged as `7a921834292609be5afb6ccb6044e299afacf2f5`.
- Published JAR: 32,593 bytes; SHA-256 `dc014e7c6fea6508c65e900b5da587274360881a29fc865490975bd6a6cd79b2`.
- JAR metadata reports version 0.2.3; it includes all six item models, six textures, both locale files and the server-side bleed handler.
- All six model UVs remain in the valid Minecraft 0..16 range; the v0.2.3 pose validator passed in CI.
- **Not yet runtime-tested in Minecraft.** Final held direction, hand contact and multiplayer combat still need playtesting.

## Continuation notes

- [HANDOFF](docs/HANDOFF.md)
- [Weapon design and balances](docs/WEAPON_DESIGN.md)
- [Test plan](docs/TEST_PLAN.md)
- [Changelog](CHANGELOG.md)
- [Source restore instructions](source/README.md)
- [v0.2.3 patch script](patches/apply_v023_patch.py)

Original user-provided `.bbmodel` files and PNGs remain byte-for-byte unchanged. Item registry IDs are preserved.
