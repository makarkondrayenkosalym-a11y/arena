# Gladiators: Endless Arena

**Development version:** v0.4.1 — arena setup, wave return flow, categorized shop and held-weapon tuning
**Minecraft:** 1.20.1 · **Forge:** 47.2.0 · **Java:** 17

The mod is a server-authoritative endless arena mode with personal coins, custom melee weapons and wave progression.

## v0.4.1 features

- **Arena selection:** use the Arena Axe. Right-click the first corner, then left-click the opposite corner. Left-click before the first right-click is rejected. The saved region is a horizontal X/Z rectangle, 8×8 to 256×256 blocks, in one dimension.
- **Persistent arena markers:** save up to 16 mob entrances and one spectator viewpoint. The wave director prefers the marked entrances and falls back to safe positions inside the arena if the custom points are obstructed or too close to players.
- **Endless waves:** the first 20 waves have authored enemy mixes and elite/boss milestones; later waves continue with a tougher mixed roster.
- **Personal economy:** players start with 20 coins and receive their own rewards for kills and wave completion. Balances persist through death.
- **Three-tab shop:** Weapons, Armor and Supplies. Press **B** by default between waves; rebind it in Options → Controls. Purchases are checked and charged on the server.
- **Death flow:** a participant who dies during an active wave becomes a spectator at the configured viewing point (or an elevated default position). They return at the next wave with full health and food.
- Arena explosions can still damage entities but do not destroy blocks inside the selected footprint.

## Install and configure an arena

1. Install Minecraft 1.20.1, Forge 47.2.0 and Java 17. Put `Gladiators-latest.jar` in the `mods` folder on both server and clients.
2. As an operator, run `/gladiators wand` and take the Arena Axe.
3. Right-click a block in one corner of the arena. Then left-click a block at the opposite corner. Both corners must be in the same dimension. The area is measured in X/Z; there is no configured vertical height limit.
4. Run `/gladiators arena info` to check the size. Run `/gladiators arena show` to display the border and saved markers with particles.
5. To choose enemy entrances, stand at each desired entrance inside the selected rectangle and run `/gladiators arena addspawn`. Repeat up to 16 times. Mobs appear around these points with a small random spread. Use `/gladiators arena clearspawns` to remove them all.
6. To choose the spectator viewpoint, stand at the balcony or viewing platform and run `/gladiators arena setspectator`.
7. Stand inside the arena and run `/gladiators start` to begin wave 1.

## Commands

| Command | Purpose |
|---|---|
| `/gladiators help` | Show help |
| `/gladiators wand` | Give the Arena Axe (operator) |
| `/gladiators arena info` | Show region bounds, mob entrances and spectator point |
| `/gladiators arena show` | Show border and markers with particles |
| `/gladiators arena addspawn` | Add a mob entrance at your position (inside the arena), up to 16 |
| `/gladiators arena clearspawns` | Remove all custom mob entrances |
| `/gladiators arena setspectator` | Save the spectator viewpoint at your position |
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
| Wave completion | 3 + floor(wave / 3), capped at 13 |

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

The shop has three tabs: **Weapons**, **Armor**, and **Supplies**. The shop is unavailable during an active wave. The Flame Sovereign's Blade remains a special reward for defeating the wave-20 Ravager boss and is not sold.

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

## Current limitations

- One saved horizontal X/Z arena per world. There is no multiple-arena manager, lobby/ready-up phase or configurable vertical boundary yet.
- Custom mob entrances are points inside the selected rectangle, not separate regions. If every configured point is blocked or too near a player, spawning falls back to safe positions elsewhere inside the arena.
- No boss-only block destruction, price editor or configurable shop GUI yet.
- The wave roster is vanilla-only. Optional integrations for Mo' Zombies, Alex's Mobs or Born in Chaos are not enabled.
- GitHub Actions verifies source restoration and compilation. A live Minecraft single-player, dedicated-server and multiplayer playtest is still required; held poses should also be checked in first-person and F5.

## Previous published release — v0.4.0

- PR #8 was merged into main as `2cf3a4f6f6e0b5d1adc1cd582d6f6f8f27b096b0`.
- Main-branch build #49731818698 succeeded and published `dist/Gladiators-latest.jar` and `dist/Gladiators-2cf3a4f.jar`.
- The v0.4.0 JAR was 81,620 bytes; SHA-256 `7ad75fcaf928666e73f83bab7d8c717ec2d06101845b551a356e9dd5709527e7`.

## v0.4.1 candidate

The v0.4.1 implementation is under [PR #9](https://github.com/makarkondrayenkosalym-a11y/arena/pull/9). The candidate JAR will be published after the PR build passes and the changes are merged. CI compilation does not replace in-game testing.

## Project notes

- [Detailed handoff](docs/HANDOFF.md)
- [Weapon and arena systems](docs/WEAPON_DESIGN.md)
- [Test plan](docs/TEST_PLAN.md)
- [Source restore](source/README.md)
