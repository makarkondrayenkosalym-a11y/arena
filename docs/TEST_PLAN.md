# Test plan — Gladiators v0.4.1

## Automated source / asset checks

- [x] Restore verified v0.2.2 source archive and apply v0.2.4/v0.2.5/v0.2.6 pose patches.
- [x] Restore the v0.3.0 arena/economy/shop feature bundle.
- [x] Apply compact-arena spawn-distance and wave-20 boss reward follow-up patch.
- [x] Existing six weapon models, source PNGs, UVs and held transforms still pass `tools/validate_assets.py`.
- [x] `tools/validate_arena_features.py` checks saved arena data, axe selection, commands, wave roster, persistent personal coins, shop and menu registration.
- [x] Original custom weapon item IDs and textures are preserved.

## Build and packaged mod

- [x] GitHub Actions PR #7 build succeeds with Java 17 / Gradle 8.5 (run #49621600409).
- [x] GitHub Actions main build #49622190059 succeeds and publishes `dist/Gladiators-latest.jar` and `dist/Gladiators-5a1780d.jar`.
- [x] Main-branch JAR reports version 0.3.0 and contains all six original weapon models/textures, the Arena Axe model and arena/shop classes (72,397 bytes; SHA-256 in HANDOFF).
- [ ] Dedicated Forge 1.20.1 server starts and registers the menu/items/commands and key mapping.

## Arena selection / commands — runtime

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
- [ ] Arena explosions still hurt players/mobs but do not destroy selected blocks.

## Economy / shop — runtime

- [ ] First arena entry gives 20 coins and one weak Fork, once per player.
- [ ] Player kill rewards are credited to the correct killer; projectile kills also credit owner.
- [ ] Wave completion reward is delivered to each eligible participant, not pooled.
- [ ] Coin balance persists after death and re-login.
- [ ] Shop screen opens with 14 offers, tabs switch between Weapons/Armor/Supplies, and live balance is synced.
- [ ] B opens the shop between waves and can be rebound in Controls; shop purchases are rejected during an active wave.
- [ ] Purchases charge the correct amount, item goes into inventory or drops if full, and insufficient balance is rejected.
- [ ] Wave-20 Ravager drops/grants the Flame Sovereign's Blade to its credited killer.
- [ ] Up to 16 mob entrance points can be added, saved across relog/restart and cleared; the director prefers them and safely falls back if obstructed.
- [ ] A player who dies in an active wave becomes a spectator at the saved/default viewing point and returns with full health at the next wave; test when every participant dies and with a non-overworld arena.

## Combat / integration checks

- [ ] Existing six weapons and their abilities are unchanged from v0.2.6.
- [ ] Test 2–4 players on a dedicated server and single-player integrated server.
- [ ] Verify chunk loading, mob AI/pathfinding, server performance and no persistent orphan wave mobs.

## Known limitations

- No live Minecraft runtime playtest has yet been completed by the automated build. The checkboxes above are pending until the user tests them in-game.
- The arena is one horizontal X/Z rectangle per world; it has no configured height, multiple arena manager, ready lobby or custom height boundary. Custom mob entrances and one spectator viewpoint are now available.
- No lobby/ready state, multiple-arena manager, configurable prices, custom arena-height boundary or optional third-party mob integrations yet. Spectator return, spawn markers and shop keybind now have runtime checks above.
