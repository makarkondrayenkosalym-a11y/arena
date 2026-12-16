# Gladiators: Endless Arena

**Current milestone:** v0.4.1 — arena setup, wave return flow, categorized shop and held-weapon tuning  
**Minecraft:** 1.20.1 · **Forge:** 47.2.0 · **Java:** 17

The mod now has its first playable arena loop built around the existing six custom weapons. Arena setup and wave control are server-side; each player has a separate persistent coin balance.

## What is in v0.4.0

- Special **Arena Axe**: right-click one block for corner 1, left-click the opposite block for corner 2. Left-click before the first right-click is rejected. The saved region is a horizontal X/Z rectangle, 8×8 to 256×256, in one dimension. `/gladiators arena show` displays the outline.
- Persistent arena markers: up to 16 mob spawn points and one spectator viewpoint, saved with the world. The wave director tries the custom entrances first and falls back to safe positions elsewhere inside the arena.
- Endless server-side wave manager. First 20 waves use vanilla hostile mobs; later waves continue with a tougher mixed roster.
- Increasing enemy count, health/damage, armour and movement speed. Fast zombies appear from wave 4; armoured zombies from wave 8. Wave 10 introduces a witch elite, wave 15 a Ravager elite, and wave 20 a Ravager boss.
- Personal coins: start with 20, earn coins for kills according to mob danger and get a separate payout for every participant who is online when a wave is completed.
- 14-offer shop split into **Weapons**, **Armor** and **Supplies** tabs. Press **B** by default to open it between waves; the key is rebindable in Controls. Purchases remain server-validated.
- Defeating the wave-20 Ravager boss grants the unique Flame Sovereign's Blade. It is intentionally not sold in the regular shop.
- Players who die during a wave become spectators at the configured viewpoint (or a default overhead view) and return with full health at the next wave. Creeper and other explosion block damage is suppressed inside the selected arena; entity damage still applies.

## Install / setup

1. Install Minecraft 1.20.1, Forge 47.2.0 and Java 17.
2. Put `Gladiators-latest.jar` in the server/client `mods` folder. All players joining a modded server need the mod.
3. In-game as an operator, run `/gladiators wand`.
4. Hold the Arena Axe. Right-click a block for the first corner; left-click the opposite corner. Choose both corners in the same dimension.
5. Check the selection with `/gladiators arena info`.
6. Stand inside the selected area and run `/gladiators start`.

## Commands

| Command | Purpose |
|---|---|
| `/gladiators help` | Show help |
| `/gladiators wand` | Give the Arena Axe (operator) |
| `/gladiators arena info` | Show dimensions and size (operator) |
| `/gladiators arena clear` | Stop and clear the selection and its markers (operator) |\n| `/gladiators arena show` | Show the border, mob entrances and spectator point with particles (operator) |\n| `/gladiators arena addspawn` | Add a mob entrance at your feet, up to 16 (operator) |\n| `/gladiators arena clearspawns` | Remove all custom mob entrances (operator) |\n| `/gladiators arena setspectator` | Save the spectator viewpoint at your position (operator) |
| `/gladiators start` | Start wave 1 (operator; an active player must be inside) |
| `/gladiators stop` | Stop and remove current wave mobs (operator) |
| `/gladiators status` | Show arena state |
| `/gladiators shop` | Open the shop between waves |\n| `B` | Open the shop between waves (rebindable in Controls) |
| `/gladiators coins` | Show your personal balance |
| `/gladiators givecoins <player> <amount>` | Admin economy command |

## Economy and shop

A newly initialized player receives a weak Fork and 20 starting coins (once per player). Coins persist through death and are never pooled. The shop is divided into Weapons, Armor and Supplies tabs and is available between waves.

| Reward / item | Coins |
|---|---:|
| Zombie, Skeleton, Spider, Creeper, Drowned, Husk, Stray, Slime | 2 |
| Cave Spider | 3 |
| Pillager, Blaze, Phantom | 4 |
| Vindicator, Piglin Brute | 5 |
| Witch, Enderman | 6 |
| Ravager | 12 |
| Wave completion | 3 + floor(wave / 3), capped at 13 |

| Shop offer | Price |
|---|---:|
| Club (Bat) | 12 |
| Stone Sword | 30 |
| Bow | 50 |
| Machete | 65 |
| Chainmail Chestplate | 70 |
| Spear | 85 |
| Dragon Sword | 130 |
| Sledgehammer | 160 |
| Shield | 45 |
| 16 Arrows | 10 |
| 4 Cooked Beef | 12 |
| Golden Apple | 80 |\n| Fork | 4 |\n| Blood Emerald Axe | 260 |

## First 20 waves

| Waves | Main enemies / escalation |
|---|---|
| 1 | Zombies only |
| 2–3 | Zombies + spiders |
| 4–5 | Husk, spider, zombie; occasional fast zombie |
| 6–7 | Creeper, skeleton, spider, zombie; armour scaling begins |
| 8–9 | Drowned, stray, cave spider, husk; armoured zombies appear |
| 10 | Witch elite with mixed pillagers, skeletons and zombies |
| 11–12 | Pillagers, skeletons and zombies |
| 13 | Endermen and spiders |
| 14 | Vindicators and creepers |
| 15 | Ravager elite and vindicators |
| 16 | Witches and pillagers |
| 17 | Phantoms and strays |
| 18 | Ravagers and vindicators |
| 19 | Blazes, endermen and witches |
| 20 | Ravager boss with witches, vindicators and pillagers |
| 21+ | Endless mixed pool of Ravagers, Witches, Blazes, Endermen, Vindicators, Phantoms, Creepers and Pillagers |

Wave size is `min(32, 4 + wave + min(6, 2 × (players - 1)))`. Mob health, damage, armour and speed also scale by wave.

## Known scope limits

- One saved rectangular X/Z arena per world; no multiple-arena manager or custom spawn-point editor yet.
- No separate lobby/ready-up phase, spectator-on-death flow, respawn-next-wave flow or shop keybind yet; use the commands above.
- Wave roster is vanilla-only for this milestone. Optional Mo' Zombies/Alex's Mobs/Born in Chaos integrations are not enabled yet.
- The shop has three category tabs and a rebindable key; no config GUI or admin price editor yet.
- Actual Forge compilation and automated model/feature checks run in GitHub Actions. A live Minecraft single-player, dedicated-server and multiplayer playtest is still required.

## Previous published build — v0.4.0

- PR #8 merged into main as 2cf3a4f6f6e0b5d1adc1cd582d6f6f8f27b096b0.
- Main-branch GitHub Actions run #49731818698 succeeded: source restore, both validators, Forge 1.20.1 / Forge 47.2.0 / Java 17 compilation and JAR publication.
- Published files: dist/Gladiators-latest.jar and dist/Gladiators-2cf3a4f.jar.
- JAR metadata: mod ID gladiators, version 0.4.0; size 81,620 bytes; SHA-256 7ad75fcaf928666e73f83bab7d8c717ec2d06101845b551a356e9dd5709527e7.
- Both user-designed models and both exact PNG textures are present in the JAR. Live first-person/F5 posing and multiplayer gameplay still require in-game testing.

## Build verification

- [PR #7](https://github.com/makarkondrayenkosalym-a11y/arena/pull/7) merged to `main` as `5a1780db303b274ac6184f53b6e5433079b99193`.
- [Main-branch GitHub Actions build #49622190059](https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49622190059) succeeded: source restore, both validators, Forge compilation and JAR publication.
- Published files: `dist/Gladiators-latest.jar` and `dist/Gladiators-5a1780d.jar`.
- JAR metadata reports version 0.3.0; size 72,397 bytes; SHA-256 `7ce87c0f8fb7dc560c7f95406415ada9d5c10d137294035482d66e99a23bb6ea`.
- The JAR contains all six original weapon models/textures, the Arena Axe model, arena/wave/economy/shop classes, both language files and the existing bleed handler.
- Actual single-player, dedicated-server and multiplayer gameplay still needs live testing; successful compilation does not prove runtime balance or mob pathfinding.

## Project notes

- [Detailed handoff](docs/HANDOFF.md)
- [Weapon and arena systems](docs/WEAPON_DESIGN.md)
- [Test plan](docs/TEST_PLAN.md)
- [Source restore](source/README.md)
- [v0.3.0 bundle restore patch](patches/apply_v030_patch.py)
- [v0.3.0 follow-up patch](patches/apply_v030a_patch.py)
\n\n## v0.4.1 candidate\n\nThe v0.4.1 changes are being built in [PR #9](https://github.com/makarkondrayenkosalym-a11y/arena/pull/9). The build must pass before the candidate JAR is published. A successful CI build does not replace a live Minecraft runtime playtest.\n