# Gladiators: Endless Arena

**Current milestone:** v0.2.1 — Blockbench UV and item-display correction  
**Minecraft:** 1.20.1 · **Forge:** 47.2.0 · **Java:** 17

This is the user's standalone Minecraft Forge mod project. The current build focuses on six custom weapons and their 3D models/effects. The arena-selection tool, endless waves, lobby flow, personal currency and between-wave shop are future milestones, not implemented yet.

## Download

- **Mod JAR:** [Download Gladiators-latest.jar](dist/Gladiators-latest.jar) — v0.2.1, CI build #8 succeeded.
- **Source project:** [Restore instructions and archive parts](source/README.md). Includes the original Blockbench models and textures, runtime models/textures, Java source, Gradle files and docs.

## v0.2.1 fixes

- Normalize Blockbench UV pixels into Minecraft's 0..16 item-model UV coordinate space.
- Preserve all original texture PNGs unchanged.
- Enlarge Bat and Machete in hand and inventory contexts.
- Reverse Machete's first-person cant to stop the blade leaning screen-left.
- Add an asset validator for source/runtime UV and texture integrity.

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

- [HANDOFF — project state, build checksum and next steps](docs/HANDOFF.md)
- [Weapon design and model/texture mapping](docs/WEAPON_DESIGN.md)
- [Test plan](docs/TEST_PLAN.md)
- [Source restore instructions](source/README.md)

## Decisions already confirmed by the user

Mixed historical/fantasy theme; server-first multiplayer; endless waves; personal coins; shop between waves opened by key; on death become spectator and return next wave; only bosses may break a limited safe block set; match can start by admin command or self-ready lobby; Arena Wand selects opposite corners with left/right click; future optional integrations for Alex's Mobs, Born in Chaos, Mowzie's Mobs and L_Ender's Cataclysm.

## Build status

GitHub Actions run #8 succeeded: source restore and SHA-256 verification, asset validator, Java 17, Gradle 8.5, Forge build, workflow artifact upload and JAR publication all passed ([run #8](https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49595038363)). The published file is `dist/Gladiators-latest.jar` (30,036 bytes; SHA-256 `c0188e230e3b16c0e2f74db3145d6f7afcd27467945c974f11b7fc99c2b75fba`). It contains six item model JSONs and six item textures; all model UV values are within 0..16. The original source PNGs are preserved byte-for-byte. The JAR has **not yet been tested by launching Minecraft**; in-game rendering, hand transforms and combat balance remain to be verified.

## Scope warning

This repository is not yet a full wave/arena game mode. The present milestone implements the weapons only. See the handoff document before adding systems so the next contributor preserves the user's decisions and the existing model source files.
