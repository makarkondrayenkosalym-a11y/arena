# Gladiators: Endless Arena

**Current milestone:** v0.2.2 — hand poses, spear length and combat balance  
**Minecraft:** 1.20.1 · **Forge:** 47.2.0 · **Java:** 17

A standalone Forge mod with six custom 3D weapons. Arena selection, endless waves, lobby, personal coins and shop remain future milestones.

## v0.2.2 highlights

- Machete and Chinese Dragon Sword grips shifted to the hand pivot so the player holds their handles.
- Bat enlarged and moved slightly forward; Sledgehammer enlarged and turned outward.
- Spear geometry lengthened 1.75× around its grip, with increased reach.
- Flame Sovereign's Blade keeps its first-person size and is slightly larger in F5.
- Server-side bleeding for Machete and Dragon Sword; Sledgehammer now applies a short shockwave effect to nearby mobs.
- Weapon damage, attack speed, durability and Flame Wave balance updated.

## Weapon balance

| Weapon | Damage | Attack speed | Special |
|---|---:|---:|---|
| Bat (starter) | 4.5 | 1.55 | Strong knockback |
| Machete | 5.2 | 2.10 | 22% chance to bleed for 3 seconds |
| Chinese Dragon Sword | 7.0 | 1.65 | Every third landed hit bleeds for 4 seconds |
| Spear | 5.8 | 0.90 | +2.2 reach; brief Slowness |
| Sledgehammer | 10.5 | 0.65 | 3.2 splash damage, knockback and brief Slowness |
| Flame Sovereign's Blade | 10.5 | 1.10 | Fire, third-hit burst, finisher heal, Flame Wave (6 damage, 6 targets, 16-second cooldown) |

These are final attack attribute totals including vanilla base values. In-game combat and hand poses still need user playtesting.

## Download

The published `dist/Gladiators-latest.jar` should only be used for v0.2.2 after the GitHub Actions build for this change succeeds. Until then, the current main-branch JAR is v0.2.1.

## Continuation notes

- [HANDOFF](docs/HANDOFF.md)
- [Weapon design and balances](docs/WEAPON_DESIGN.md)
- [Test plan](docs/TEST_PLAN.md)
- [Changelog](CHANGELOG.md)
- [Source restore instructions](source/README.md)

All original user-provided `.bbmodel` files and PNGs are kept byte-for-byte in `docs/models/source/`. Runtime PNGs are also unchanged. Mod ID and existing item registry IDs stay the same; `sword2` is only renamed in the displayed name to preserve existing worlds.
