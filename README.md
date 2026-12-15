# Gladiators: Endless Arena

**Current milestone:** v0.2.4 — individual weapon pose corrections  
**Minecraft:** 1.20.1 · **Forge:** 47.2.0 · **Java:** 17

A standalone Forge mod with six custom 3D weapons. Arena selection, endless waves, lobby, personal coins and shop remain future milestones.

## Download

- **[Download Gladiators-latest.jar](dist/Gladiators-latest.jar)** — v0.2.4, published after the successful main-branch CI build.
- [Source restore instructions](source/README.md) — restores the unchanged v0.2.2 archive, applies the v0.2.4 pose patch and runs the asset validator.

## v0.2.4 changes

- Bat restored exactly to its v0.2.2 held pose; no enlargement or extra position change.
- Machete, Spear and Sledgehammer restored to their original v0.2.2 held yaw rather than applying the blanket v0.2.3 yaw reversal.
- Spear restored to its v0.2.2 length and held scale. The extra 25% stretch from v0.2.3 is removed to prevent screen clipping.
- Dragon Sword keeps the original v0.2.2 model and facing direction, with its held position lowered further in first- and third-person.
- Flame Sovereign's Blade receives a separate +90-degree Y rotation in held contexts. GUI, ground and item-frame presentations are not changed.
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

The v0.2.4 build is being validated by GitHub Actions. The release JAR link above is updated automatically after a successful merge to main.

- The source archive remains SHA-256 verified before extraction.
- CI runs the asset/UV validator before compiling with Java 17 and Gradle 8.5.
- The six source Blockbench models and PNG textures remain unchanged.
- Actual first-person and F5 appearance still requires a live Minecraft 1.20.1 Forge 47.2.0 check.

## Continuation notes

- [HANDOFF](docs/HANDOFF.md)
- [Weapon design and balances](docs/WEAPON_DESIGN.md)
- [Test plan](docs/TEST_PLAN.md)
- [Changelog](CHANGELOG.md)
- [Source restore instructions](source/README.md)
- [v0.2.4 patch script](patches/apply_v024_patch.py)

Item registry IDs are preserved.
