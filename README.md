# Gladiators: Endless Arena

**Development version:** v0.4.7 — staged reinforcements and special challenge waves
**Minecraft:** 1.20.1 · **Forge:** 47.2.0 · **Java:** 17

The mod is a server-authoritative endless arena mode with custom weapons, personal coins and wave progression.

## v0.4.7 changes

- **Staged attacks:** a wave opens with a first assault of 3–6 enemies. Remaining enemies arrive in reinforcements of up to 4 mobs every 8 seconds, so the arena keeps pressure on the players instead of spawning the entire wave at once.
- **No false wave clears:** a wave remains active while any planned reinforcements are queued, even when the arena is temporarily empty of enemies.
- **Saved reinforcement queue:** pending enemy count, timer and next roster index are persisted in world data, so restarting a server does not silently discard the rest of an active wave.
- **Challenge waves:** every fifth wave adds 2 enemies, grants 2 extra coins on completion and introduces glowing elite champions. Wave 10/30-style coven events, wave 15/35-style sieges and wave 20/40-style boss waves receive distinct warnings.
- **Reinforcement recovery:** if safe spawn positions are briefly unavailable, the director retries the next group rather than counting it as defeated.

## v0.4.2 changes

- **Blood Emerald Axe** is now in the ordinary Creative inventory **Items** tab (`INGREDIENTS`), not the Combat tab. The Arena Axe used for marking the map remains in Tools & Utilities.
- **Death recovery:** when an arena participant is eliminated, the mod saves their inventory, selected hotbar slot and original game mode. Their items do not scatter around the arena. After respawning they spectate until the next wave, then return with their saved equipment and full health/food.
- **Reconnect recovery:** leaving the server while eliminated no longer loses the arena spectator state. On reconnect the player is returned to the match as a spectator; if the match has already ended, saved equipment and game mode are restored.
- **Player return point:** configure a safe position for the team with `/gladiators arena setplayer`. Without one, the director finds a safe position inside the arena.
- **Team wipe:** if all online participants are eliminated and wave mobs are still alive for 5 seconds, the remaining wave is cleared and that same wave is retried after the intermission. No wave-clear coins are paid for a failed attempt. If all mobs are already dead, the wave is completed normally.
- **Mob entrances:** up to 16 marked spawn points are supported. Individual points can now be removed by number. Mobs are kept close to the floor height of their marked gate so they do not appear on a roof or another floor far above it.
- **Shop safety:** a shop screen left open before a wave starts can no longer be used to buy items during combat; the server checks again at the moment of purchase.

## v0.4.1 features retained

- Use the Arena Axe: right-click the first corner, then left-click the opposite corner. Left-click before the first right-click is rejected. The saved region is a horizontal X/Z rectangle, 8×8 to 256×256 blocks, in one dimension.
- Save up to 16 mob entrances and one spectator viewpoint. The wave director prefers the marked entrances and falls back to safe positions inside the arena if the custom points are obstructed or too close to players.
- Endless waves: the first 20 waves have authored enemy mixes and elite/boss milestones; later waves continue with a tougher mixed roster.
- Personal economy: players start with 20 coins and receive their own rewards for kills and wave completion. Balances persist through death.
- Three-tab shop: Weapons, Armor and Supplies. Press **B** by default between waves; rebind it in Options → Controls. Purchases are checked and charged on the server.
- Arena explosions can still damage entities but do not destroy blocks inside the selected footprint.

## Install and configure an arena

1. Install Minecraft 1.20.1, Forge 47.2.0 and Java 17. Put `Gladiators-latest.jar` in the `mods` folder on both server and clients.
2. As an operator, run `/gladiators wand` and take the Arena Axe.
3. Right-click a block in one corner of the arena. Then left-click a block at the opposite corner. Both corners must be in the same dimension. The area is measured in X/Z; there is no configured vertical height limit.
4. Run `/gladiators arena info` to check the size. Run `/gladiators arena show` to display the border and saved markers with particles.
5. To choose enemy entrances, stand at each desired entrance inside the selected rectangle and run `/gladiators arena addspawn`. Repeat up to 16 times. Mobs appear around these points with a small random spread. Use `/gladiators arena removespawn <number>` to remove one point or `/gladiators arena clearspawns` to remove them all.
6. To choose where players return after being eliminated, stand on a clear block with a solid floor inside the arena and run `/gladiators arena setplayer`.
7. To choose the spectator viewpoint, stand at the balcony or viewing platform and run `/gladiators arena setspectator`.
8. Stand inside the arena and run `/gladiators start` to begin wave 1.

## Commands

| Command | Purpose |
|---|---|
| `/gladiators help` | Show help |
| `/gladiators wand` | Give the Arena Axe (operator) |
| `/gladiators arena info` | Show region bounds, mob entrances, player return point and spectator point |
| `/gladiators arena show` | Show border and markers with particles |
| `/gladiators arena addspawn` | Add a mob entrance at your position (inside the arena), up to 16 |
| `/gladiators arena removespawn <number>` | Remove one mob entrance by its current list number |
| `/gladiators arena clearspawns` | Remove all custom mob entrances |
| `/gladiators arena setplayer` | Save the safe player return position inside the arena |
| `/gladiators arena setspectator` | Save the spectator viewpoint inside the arena footprint |
| `/gladiators arena clear` | Stop the arena and clear the selection and its markers |
| `/gladiators start` | Start wave 1 (operator; an active player must be inside) |
| `/gladiators stop` | Stop waves and remove tracked wave mobs |
| `/gladiators status` | Show arena state |
| `/gladiators shop` | Open the shop when a wave is not active |
| `B` | Open the shop between waves (rebindable in Controls) |
| `/gladiators coins` | Show your personal balance |
| `/gladiators givecoins <player> <amount>` | Admin economy command |

## Economy and shop

A newly initialized player receives a weak Fork and 20 starting coins once. Players who received the earlier club keep it. Coins are personal and persist through death.

| Reward | Coins |
|---|---:|
| Zombie, Skeleton, Spider, Creeper, Drowned, Husk, Stray, Slime | 2 |
| Cave Spider | 3 |
| Pillager, Blaze, Phantom | 4 |
| Vindicator, Piglin Brute | 5 |
| Witch, Enderman | 6 |
| Ravager | 12 |
| Wave completion | 3 + min(10, floor(wave / 3)); +2 on each fifth wave |

| Shop offer | Price |
|---|---:|
| Fork | 4 |
| Club (Bat) | 12 |
| Stone Sword | 30 |
| Shield | 45 |
| Bow | 50 |
| Machete | 65 |
| Chainmail Chestplate | 70 |
| Spear | 85 |
| Dragon Sword | 130 |
| Sledgehammer | 160 |
| Blood Emerald Axe | 260 |
| 16 Arrows | 10 |
| 4 Cooked Beef | 12 |
| Golden Apple | 80 |

The shop has three tabs: **Weapons**, **Armor**, and **Supplies**. The shop is unavailable during an active wave, including purchases from a screen that was already open. The Flame Sovereign's Blade remains a special reward for defeating the wave-20 Ravager boss and is not sold.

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

Wave size is `min(32, 4 + wave + min(6, 2 × (players - 1)) + 2 on every fifth wave)`. The director opens with 3–6 mobs and releases the rest in groups of up to 4 every 8 seconds. Mob health, damage, armour and speed scale by wave; every fifth wave also adds glowing elite champions.

## Current limitations

- One saved horizontal X/Z arena per world. There is no multiple-arena manager, lobby/ready-up phase or configurable vertical boundary yet.
- Custom mob entrances are points inside the selected rectangle, not separate regions. If every configured point is blocked or too near players, spawning falls back to safe positions elsewhere inside the arena.
- No boss-only block destruction, price editor or configurable shop GUI yet.
- The wave roster is vanilla-only. Optional integrations for Mo' Zombies, Alex's Mobs or Born in Chaos are not enabled.
- GitHub Actions verifies source restoration and compilation. A live Minecraft single-player, dedicated-server and multiplayer playtest is still required; held poses should also be checked in first-person and F5.

## Latest published main build before v0.4.7

- Main is currently v0.4.6. PR #14 merged as a678f181e033aad7a526ac191f065c7740510d49; main build #50606230452 succeeded (Java 17 / Gradle 8.5 / Forge 1.20.1).
- The published JAR has mod ID gladiators, version 0.4.6; size 97,793 bytes; SHA-256 fd420430617c1d317f4ee85ceeb07f737db748071e017a9bdb1dceaedae5103b.
- v0.4.7 is under development in PR #15. Do not treat it as published until its checks pass, it is merged, and the main workflow publishes the JAR.

## Runtime test status

Source validators and Forge compilation pass. A live Minecraft single-player, dedicated-server and multiplayer playtest has not yet been performed. In particular, verify Creative tab placement, saved inventory/game mode across death and reconnect, team-wipe retries, custom spawn points and shop purchase locking in-game.

## Project notes

- [Detailed handoff](docs/HANDOFF.md)
- [Weapon and arena systems](docs/WEAPON_DESIGN.md)
- [Test plan](docs/TEST_PLAN.md)
- [Source restore](source/README.md)
