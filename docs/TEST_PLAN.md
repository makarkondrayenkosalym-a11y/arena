# Test plan — Gladiators v0.4.7

## Automated source / asset checks

- [x] Restore verified v0.2.2 source archive and apply v0.2.4/v0.2.5/v0.2.6 pose patches.
- [x] Restore the v0.3.0 arena/economy/shop feature bundle.
- [x] Apply compact-arena spawn-distance and wave-20 boss reward follow-up patch.
- [x] Existing six weapon models, source PNGs, UVs and held transforms still pass `tools/validate_assets.py`.
- [x] `tools/validate_arena_features.py` checks saved arena data, wave roster, personal economy/shop, death/reconnect recovery, full-team wipe, player return point and Creative tab placement.
- [x] Original custom weapon item IDs and textures are preserved.

## Build and packaged mod

- [x] GitHub Actions PR #10 build #49739051891 succeeds with Java 17 / Gradle 8.5 / Forge 1.20.1.
- [x] GitHub Actions main build #49739203111 succeeds and publishes `dist/Gladiators-latest.jar` and `dist/Gladiators-bf5269f.jar`.
- [x] Main-branch JAR reports version 0.4.2; size 96,109 bytes; SHA-256 `3093f5df33bc72731d6952850ee3924c76b0f0804ba522bb078c9e4effc4d1d6`.
- [ ] Dedicated Forge 1.20.1 server starts and registers the menu/items/commands and key mapping.

## Arena selection / commands — runtime

- [ ] Blood Emerald Axe appears in the ordinary Creative Items/Ingredients tab, not Combat; Arena Axe remains in Tools & Utilities.
- [ ] /gladiators arena setplayer accepts only a safe clear block over solid floor inside the arena; preview marker is visible and persists after restart.
- [ ] /gladiators arena removespawn 1 removes only the first saved point; invalid/out-of-range point numbers are rejected.

- [ ] `/gladiators wand` gives the Arena Axe.
- [ ] Right-click first corner and left-click opposite corner; selection works in Survival and Creative without breaking blocks. LMB before RMB is rejected.
- [ ] Rejects too-small/too-large selection and corners from different dimensions.
- [ ] Particle outline is visible; selection persists after world restart. `/gladiators arena show` shows the saved border.
- [ ] `/gladiators arena info`, `clear`, `status`, `start`, `stop` work with appropriate permissions.
- [ ] Stop command removes all tracked wave mobs without affecting non-wave mobs.

## Waves / mob behavior — runtime

- [ ] Wave 1 starts with zombies and adds mobs only inside the selected region.
- [ ] 10-second intermission works; director waits if no active player is in the arena.
- [ ] First 20 waves match the roster in README/WEAPON_DESIGN.
- [ ] Fast zombies begin at wave 4; armoured zombies at wave 8; iron gear at wave 15.
- [ ] Health/damage/armor/speed scaling applies correctly; 21+ continues with endless mix.
- [ ] Wave mob counter reaches zero after all tracked mobs die; no wave stalls after death/despawn.
- [ ] Wave opens with a first assault of 3–6 enemies; remaining enemies spawn in groups of up to four every eight seconds.
- [ ] Kill the opening group early: the wave stays active and does not award completion while reinforcement spawns are pending.
- [ ] HUD shows the number of pending reinforcements and time until the next group.
- [ ] Stop/restart the dedicated server during an active wave with pending reinforcements; remaining count, delay and roster progression restore without duplicating or losing mobs.
- [ ] Block all safe mob spawn points before a reinforcement: the batch is retried after five seconds, and the wave is not silently cleared.
- [ ] Eliminate all players while reinforcements are queued: team-wipe handling cancels the queued batch, retries the same wave, and grants no clear reward.
- [ ] Waves 5, 10, 15 and 20 display distinct event warnings; every fifth wave includes two bonus enemies, glowing elite champions and a +2 coin wave-clear bonus.
- [ ] Siege challenge elites at waves 15/30/45 receive the stronger health/armour modifier; boss milestones retain their boss identity.
- [ ] Arena explosions still hurt players/mobs but do not destroy selected blocks.

## Economy / shop — runtime

- [ ] First arena entry gives 20 coins and one weak Fork, once per player.
- [ ] Player kill rewards are credited to the correct killer; projectile kills also credit owner.
- [ ] Wave completion reward is delivered to each eligible participant, not pooled.
- [ ] Coin balance persists after death and re-login.
- [ ] Shop screen opens with 14 offers, tabs switch between Weapons/Armor/Supplies, and live balance is synced.
- [ ] If the shop is opened during intermission and a wave starts while it remains open, clicking an offer is rejected server-side and coins are not spent.
- [ ] B opens the shop between waves and can be rebound in Controls; shop purchases are rejected during an active wave.
- [ ] Purchases charge the correct amount, item goes into inventory or drops if full, and insufficient balance is rejected.
- [ ] Wave-20 Ravager drops/grants the Flame Sovereign's Blade to its credited killer.
- [ ] Up to 16 mob entrance points can be added, saved across relog/restart, removed individually by /gladiators arena removespawn <number> or cleared; the director prefers them and safely falls back if obstructed.
- [ ] A player eliminated during a wave keeps their inventory, selected hotbar slot and original Survival/Adventure/Creative mode; after respawning they spectate and return at the next wave with full health/food.
- [ ] A player who disconnects while eliminated returns as a spectator on reconnect; if the arena was stopped while they were offline, their saved inventory and game mode are restored.
- [ ] An operator-configured player return point works after relog/world restart; unsafe or obstructed points are rejected/fall back to a safe position within the arena.
- [ ] If all online participants are eliminated while wave mobs remain, after five seconds the mobs are removed and the same wave is retried after intermission without a clear reward. If all wave mobs have died first, the wave completes and pays normally.
- [ ] A living participant outside the arena prevents false team-wipe detection.
- [ ] Custom mob spawn points are used close to their marked floor height; the director does not select a roof or another floor far above the point.

## Combat / integration checks

- [ ] Existing six weapons and their abilities are unchanged from v0.2.6.
- [ ] Test 2–4 players on a dedicated server and single-player integrated server.
- [ ] Verify chunk loading, mob AI/pathfinding, server performance and no persistent orphan wave mobs.

## v0.4.7 automated changes

- [ ] GitHub Actions compiles the v0.4.7 staged-reinforcement patch and passes both asset and arena-feature validators.
- [ ] Test saved reinforcement state across a world/server restart, including when a reinforcement timer is halfway complete.
- [ ] Test challenge-wave rewards for solo and multiplayer participants; verify the +2 bonus is paid once per completed challenge wave and not after a team wipe.

## Known limitations

- No live Minecraft runtime playtest has yet been completed by the automated build. The new reinforcement and challenge-wave checks are also pending in-game. The checkboxes above are pending until the user tests them in-game, especially inventory restore, reconnect, team wipe and the ordinary Creative Items tab.
- The arena is one horizontal X/Z rectangle per world; it has no configured height, multiple arena manager, ready lobby or custom height boundary. Custom mob entrances and one spectator viewpoint are now available.
- No lobby/ready state, multiple-arena manager, configurable prices, custom arena-height boundary or optional third-party mob integrations yet. v0.4.2 adds inventory-safe spectator return, reconnect recovery and same-wave retry; v0.4.7 adds staged reinforcement waves but this also needs live runtime testing.
