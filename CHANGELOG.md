## 0.4.6 — hand-seated weapons and clearer shop feedback

- Lowered the Fork grip in first- and third-person, so its handle sits closer to the hand.
- Lowered the Blood Emerald Axe further and flipped its held yaw so the cutting face points outward instead of toward the wielder; removed the previous awkward roll.
- Reworked the B-shop hover line to show the selected item name, price and whether the player can afford it; price labels now include the coin unit and remain centered in their cards.
- Added a soft experience-orb pickup sound after a successful purchase. Server-side balance checks, item delivery and all prices remain unchanged.
- Preserved GUI, ground and fixed item transforms, textures, model geometry, item IDs, combat stats and wave logic.

# Changelog

## 0.4.7 — staged reinforcements and challenge waves

- Split each wave into an opening assault and timed reinforcement groups of up to four enemies every eight seconds.
- Persist pending spawn count, reinforcement timer and next enemy-roster index in arena saved data. Active waves cannot clear while enemies remain queued.
- Added challenge events every fifth wave with two bonus enemies, two bonus wave-clear coins and glowing elite champions.
- Added distinct challenge callouts for blood rushes, witch covens, sieges and boss waves; special events are announced during the intermission.
- If a reinforcement batch cannot find safe spawn positions, retry it after five seconds without deleting the pending enemies.



## 0.4.2 — arena lifecycle and creative inventory

- Moved Blood Emerald Axe from Creative Combat to the ordinary Items/Ingredients tab; kept Arena Axe in Tools & Utilities.
- Added a configurable player return point with a safety check and particle preview.
- Saved eliminated players' inventory, selected slot and game mode; suppresses item drops during arena elimination and restores the player for the next wave.
- Added reconnect recovery for eliminated participants and restoration when the arena is stopped.
- Added same-wave retry after a five-second full-team wipe; no clear reward is granted for a failed attempt.
- Tightened custom mob gate height checks to prevent spawning on roofs/other floors far above the marked point.
- Added /gladiators arena removespawn <number> and a server-side purchase-time shop lock.


## 0.3.0 — arena, endless waves, personal coins and shop

- Added the Arena Axe: right-click first corner, left-click opposite corner; persistent X/Z selection from 8×8 to 256×256 blocks, one dimension, with particle outline.
- Added operator/player commands under `/gladiators` for help, selection, arena info/clear, starting/stopping waves, status, shop, coin balance and admin coin grants.
- Added an endless wave director, 10-second intermissions, participant tracking and server-side mob counts.
- Added vanilla hostile-mob roster across the first 20 waves and an endless higher-tier mix after wave 20.
- Added wave scaling: more enemies, health/damage growth, armour from wave 6 and faster movement from wave 7; fast zombies from wave 4 and armoured zombies from wave 8.
- Added personal persistent coin balances, 20 starting coins, per-kill reward tiers and per-player wave-clear reward.
- Added a 12-offer shop with progression from club and stone sword to custom melee weapons, bow/ammo, shield, chainmail and supplies.
- Added a wave-20 Ravager boss reward: Flame Sovereign's Blade.
- Protected selected arena blocks from explosion destruction while retaining explosion damage to entities.
- Original Blockbench assets, six existing weapons, textures and registry IDs retained.



## 0.2.6 — straight, forward-facing held blades

- Machete, Chinese Dragon Sword and Flame Sovereign's Blade: set held Y rotation to 0° so the blade faces straight forward, Z roll to 0° so it stands upright, and X pitch to -12° for a slight forward angle.
- Machete: moved toward the centre of the first-person view, lower and slightly forward to stop clipping off the right edge.
- Dragon Sword: lowered and centred slightly so the character holds it more naturally.
- Flame Sovereign's Blade: nudged lower and slightly left/forward; its current Y-facing values and scale are retained.
- Sledgehammer, Bat and Spear remain unchanged from v0.2.5.
- No changes to textures, registry IDs, non-held transforms or combat balance.



## 0.2.5 — final per-weapon held-pose tuning

- Dragon Sword and Machete held yaw rotated 180° so their blades face away from the player; both moved slightly forward and lower.
- Sledgehammer turned a small 8° to the right (mirrored for the left hand) and moved slightly forward.
- Bat moved slightly forward and down without changing its orientation or scale.
- Spear lengthened by 18% around the hand-grip pivot and increased moderately in held scale.
- Flame Sovereign's Blade reversed another 180° from v0.2.4, shifted left/down/forward.
- Non-held GUI/ground/item-frame transforms and all combat values remain unchanged.



## 0.2.4 — individual held-pose corrections

- Restored the Bat to its original v0.2.2 pose and removed the v0.2.3 size/position changes.
- Restored the Machete, Spear and Sledgehammer held yaw to their v0.2.2 per-model orientation instead of applying a blanket yaw reversal.
- Removed the extra 25% Spear stretch and restored its v0.2.2 held scale to reduce first-person clipping.
- Lowered the Dragon Sword further while retaining its original geometry and facing direction.
- Rotated Flame Sovereign's Blade +90 degrees around Y in held contexts.
- No damage, durability, attack speed or ability timing changed.



## 0.2.3 — outward weapon direction and grip-height correction

- Reversed the previously applied Y-yaw direction for Bat, Machete, Chinese Dragon Sword, Spear and Sledgehammer in first-/third-person and left-/right-hand contexts. The striking side is now oriented away from the wielder.
- Lowered Bat slightly so the handle sits more naturally in the hand; enlarged it a little.
- Lowered Machete and Chinese Dragon Sword slightly so the handles sit closer to the hand.
- Lengthened the Spear a further 25% around the shaft grip point and increased its held scale.
- Left Flame Sovereign's Blade transforms untouched, as previously requested.
- No weapon damage values or ability timings changed from v0.2.2.

## 0.2.2 — hand poses, spear size and weapon balance

- Moved the Machete and Chinese Dragon Sword model-space grips to the hand pivot so the player holds their handles rather than the blade.
- Increased the Machete, Bat and Sledgehammer hand silhouettes; shifted the Bat slightly forward in both first- and third-person display contexts.
- Lengthened the Spear geometry by 1.75× around the grip point; increased first-/third-person display size and reach bonus.
- Turned the Machete, Dragon Sword and Sledgehammer outward to show the striking face/blade instead of the edge facing back toward the wielder.
- Kept the Flame Sovereign's Blade first-person size unchanged and increased its third-person/F5 size slightly.
- Rebalanced the Bat as a starter weapon; lowered Machete/Sledgehammer/Boss Blade damage and tuned attack speed/durability.
- Added server-side bleeding: Machete has a chance to bleed; every third Dragon Sword hit applies a stronger bleed.
- Sledgehammer shockwave now does moderate splash damage, knockback and brief Slowness.
- Flame Wave now has a 16-second cooldown, hits up to 6 targets and deals 6 damage; third-hit burst reduced to 3 damage.
- Renamed Sword #2 in-game to “Китайский меч «Меч Дракона»” / “Chinese Dragon Sword”. Registry ID remains `sword2`, preserving existing item data.

## 0.2.1 — texture UV and held-size correction

- Fixed Blockbench-to-Minecraft UV conversion: Blockbench pixel coordinates are normalized to Minecraft's 0..16 item-model UV space using each source texture's width and height.
- Rebuilt UVs for all six weapons directly from the original `.bbmodel` faces; 32×32 atlases are mapped at half scale, while 16×16 atlases retain their original coordinates.
- Kept the original six PNG textures byte-for-byte; no repainting or resampling.
- Increased Bat and Machete display scale and reversed the Machete first-person Z cant.
- Added `tools/validate_assets.py` to check model/texture pairing, UV conversion and display settings.

## 0.2.0 — custom weapon foundation

- Added six custom 3D weapons: Sword #2, Machete, Sledgehammer, Bat, Spear and Flame Sovereign's Blade.
- Added individual combat properties and special effects.
- Added the Flame Sovereign's Blade boss reward ability.
- Added original Blockbench models and textures to the source project.
