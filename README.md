# Gladiators: Endless Arena

**Current milestone:** v0.2.2 — hand poses, spear length and combat balance  
**Minecraft:** 1.20.1 · **Forge:** 47.2.0 · **Java:** 17

A standalone Forge mod with six custom 3D weapons. Arena selection, endless waves, lobby, personal coins and shop remain future milestones.

## Download

- **[Download Gladiators-latest.jar](dist/Gladiators-latest.jar)** — v0.2.2, published from the successful main-branch CI build.
- [Source project restore instructions](source/README.md) — includes original Blockbench models and textures, runtime models/textures, Java source, Gradle files and docs.

## v0.2.2 highlights

- Machete and Chinese Dragon Sword grips shifted to the hand pivot so the player holds their handles.
- Bat enlarged and moved slightly forward; Sledgehammer enlarged and turned outward.
- Spear geometry lengthened 1.75× around its grip, with increased reach.
- Flame Sovereign's Blade keeps its first-person size and is slightly larger in F5.
- Server-side bleeding for Machete and Dragon Sword; Sledgehammer applies splash shockwave damage, knockback and brief Slowness to nearby mobs.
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

## Verification

- [GitHub Actions build #13](https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49601872481) succeeded on `main`.
- JAR version: 0.2.2; size: 32,586 bytes.
- JAR SHA-256: `f053f99340ce1aea84cb0d2b19e5a223a090b45ad6289612fa2b2ce75b9a970e`.
- JAR contains all six item models, six textures, both locale files and the server-side bleed handler.
- All model UV values are within Minecraft's 0..16 item-model range.
- **Not yet runtime-tested in Minecraft.** Final in-game grips, render orientation and multiplayer combat still need playtesting.

## Continuation notes

- [HANDOFF](docs/HANDOFF.md)
- [Weapon design and balances](docs/WEAPON_DESIGN.md)
- [Test plan](docs/TEST_PLAN.md)
- [Changelog](CHANGELOG.md)
- [Source restore instructions](source/README.md)

All original user-provided `.bbmodel` files and PNGs are kept byte-for-byte in `docs/models/source/`. Runtime PNGs are also unchanged. Mod ID and existing item registry IDs stay the same; `sword2` is only renamed in the displayed name to preserve existing worlds.
