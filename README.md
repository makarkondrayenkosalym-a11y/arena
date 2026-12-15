# Gladiators: Endless Arena

**Current milestone:** v0.2.5 — final individual weapon pose tuning  
**Minecraft:** 1.20.1 · **Forge:** 47.2.0 · **Java:** 17

A standalone Forge mod with six custom 3D weapons. Arena selection, endless waves, lobby, personal coins and shop remain future milestones.

## Download

- **[Download Gladiators-latest.jar](dist/Gladiators-latest.jar)** — v0.2.5, published after the main-branch CI build succeeds.
- [Source restore instructions](source/README.md) — restores the unchanged v0.2.2 archive, applies the v0.2.4 and v0.2.5 pose patches and runs the asset validator.

## v0.2.5 weapon pose changes

- **Chinese Dragon Sword:** held yaw reversed by 180° so the blade faces away from the player; moved slightly forward and lowered.
- **Machete:** held yaw reversed by 180°; lowered and moved forward so its cutting edge faces the target.
- **Sledgehammer:** small mirrored 8° yaw adjustment to the right and a modest forward translation; no complete flip.
- **Bat:** orientation and scale retained; moved slightly forward and down.
- **Spear:** geometry lengthened by 18% around the shaft grip pivot Y=8; held scale increased moderately to avoid repeating the extreme v0.2.3 screen-clipping size.
- **Flame Sovereign's Blade:** held yaw reversed by another 180° from v0.2.4; shifted left, lower and forward. GUI/ground/item-frame transforms remain unchanged.
- No weapon damage values, durability or ability timings changed.

## Weapon balance (unchanged from v0.2.2)

| Weapon | Damage | Attack speed | Special |
|---|---:|---:|---|
| Bat (starter) | 4.5 | 1.55 | Strong knockback |
| Machete | 5.2 | 2.10 | 22% chance to bleed for 3 seconds |
| Chinese Dragon Sword | 7.0 | 1.65 | Every third landed hit bleeds for 4 seconds |
| Spear | 5.8 | 0.90 | +2.2 reach; brief Slowness |
| Sledgehammer | 10.5 | 0.65 | 3.2 splash damage, knockback and brief Slowness |
| Flame Sovereign's Blade | 10.5 | 1.10 | Fire, third-hit burst, finisher heal, Flame Wave (6 damage, 6 targets, 16-second cooldown) |

These are final attack attribute totals including vanilla base values.

## Verification

The automated pipeline restores the verified v0.2.2 archive, applies the v0.2.4 baseline patch, applies v0.2.5 held-pose tuning, validates assets and compiles with Java 17 / Gradle 8.5.

- The six source Blockbench models and PNG textures remain unchanged.
- First-person and F5 visual direction and hand contact still require an actual Minecraft 1.20.1 Forge 47.2.0 test; static validation cannot replace an in-game screenshot.

## Continuation notes

- [HANDOFF](docs/HANDOFF.md)
- [Weapon design and balances](docs/WEAPON_DESIGN.md)
- [Test plan](docs/TEST_PLAN.md)
- [Changelog](CHANGELOG.md)
- [Source restore instructions](source/README.md)
- [v0.2.4 baseline patch](patches/apply_v024_patch.py)
- [v0.2.5 pose patch](patches/apply_v025_patch.py)

Item registry IDs are preserved.
