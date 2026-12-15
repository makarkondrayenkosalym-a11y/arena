# Gladiators: Endless Arena

**Current milestone:** v0.2.0 — custom weapon foundation  
**Minecraft:** 1.20.1 · **Forge:** 47.2.0 · **Java:** 17

This is the user's standalone Minecraft Forge mod project. The current build focuses on six custom weapons and their 3D models/effects. The arena-selection tool, endless waves, lobby flow, personal currency and between-wave shop are future milestones, not implemented yet.

## Download

- **Source project:** [Restore instructions and archive parts](source/README.md). Includes the original Blockbench models and textures, runtime models/textures, Java source, Gradle files and docs.
- **Latest built mod JAR:** [dist/Gladiators-latest.jar](dist/Gladiators-latest.jar) (published by GitHub Actions after a successful build).

## Weapon roster

| Item | Damage | Attack speed | Special |
|---|---:|---:|---|
| Sword #2 | 8.0 | 1.60 | Every fourth hit grants Speed I briefly |
| Machete | 6.5 | 2.00 | 18% chance to poison |
| Sledgehammer | 13.0 | 0.55 | Splash damage to nearby non-player enemies |
| Bat | 7.5 | 1.25 | Strong knockback |
| Spear | 5.25 | 0.85 | +1.6 entity reach and brief Slowness |
| Flame Sovereign's Blade | 11.0 | 1.15 | Fire aura, burn, third-hit burst, finisher heal and right-click Flame Wave |

## Documentation for continuing in another chat

- [HANDOFF — project state and next steps](docs/HANDOFF.md)
- [Weapon design and model/texture mapping](docs/WEAPON_DESIGN.md)
- [Test plan](docs/TEST_PLAN.md)
- [Source restore instructions](source/README.md)

## Decisions already confirmed by the user

Mixed historical/fantasy theme; server-first multiplayer; endless waves; personal coins; shop between waves opened by key; on death become spectator and return next wave; only bosses may break a limited safe block set; match can start by admin command or self-ready lobby; Arena Wand selects opposite corners with left/right click; future optional integrations for Alex's Mobs, Born in Chaos, Mowzie's Mobs and L_Ender's Cataclysm.

## Build status

The root GitHub Actions workflow restores the source archive, builds with Temurin Java 17 and Gradle 8.5, uploads a workflow artifact, and commits a copy to `dist/Gladiators-latest.jar` after a successful push to `main`. Do not claim a runtime-verified JAR until Actions is green and the JAR has been tested in Minecraft 1.20.1 Forge 47.2.0.

## Scope warning

This repository is not yet a full wave/arena game mode. The present milestone implements the weapons only. See the handoff document before adding systems so the next contributor preserves the user's decisions and the existing model source files.
