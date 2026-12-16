# Gladiators — weapon and arena systems / v0.4.1

## Model and texture mapping

| In-game item | Source model | Source PNG | Runtime model | Runtime PNG |
|---|---|---|---|---|
| Chinese Dragon Sword (`sword2`) | `mech2.bbmodel` | `china.png` | `sword2.json` | `sword2.png` |
| Machete | `ma4ete.bbmodel` | `ma4ete.png` | `machete.json` | `machete.png` |
| Sledgehammer | `kyvalda.bbmodel` | `kyvalda.png` | `sledgehammer.json` | `sledgehammer.png` |
| Bat | `bita.bbmodel` | `bita.png` | `bat.json` | `bat.png` |
| Spear | `kope.bbmodel` | `kope.png` | `spear.json` | `spear.png` |
| Flame Sovereign's Blade | `mechboss.bbmodel` | `mechboss.png` | `flame_boss_sword.json` | `flame_boss_sword.png` |
| Blood Emerald Axe (`blood_emerald_axe`) | `topor.bbmodel` | `topor.png` | `blood_emerald_axe.json` | `blood_emerald_axe.png` |
| Fork (`fork`) | `vilka.bbmodel` | `vilka.png` | `fork.json` | `fork.png` |

Original model and texture source files stay in `docs/models/source/`; no original PNG is painted, resized or replaced. Runtime texture PNGs remain byte-identical copies.

## v0.2.2 balance

Final attack damage and attack speed shown below include vanilla base values.

| Item | Damage | Attack speed | Durability | Ability |
|---|---:|---:|---:|---|
| Bat | 4.5 | 1.55 | 300 | Starter weapon; strong knockback and dust feedback. |
| Machete | 5.2 | 2.10 | 500 | 22% chance to apply bleed for 60 ticks, 0.5 damage each second (1.5 total). |
| Chinese Dragon Sword | 7.0 | 1.65 | 1,400 | Every third landed hit applies bleed for 80 ticks, 0.75 damage each second (3 total). |
| Spear | 5.8 | 0.90 | 650 | +2.2 entity reach; Slowness I for 24 ticks. |
| Sledgehammer | 10.5 | 0.65 | 800 | Main hit plus 3.2 splash damage within 2.4 blocks; secondary mobs are knocked back and slowed for 30 ticks. Players/allies excluded. |
| Flame Sovereign's Blade | 10.5 | 1.10 | 3,200 | 4-second burn; every third hit 3 AoE damage within 2.5 blocks; finisher heals 1 HP; right-click Flame Wave deals 6 damage up to 8 blocks to at most 6 mobs, 16-second cooldown. |

### Ability notes

- Bleeding is applied and ticked on the logical server. Refreshing bleed extends duration and keeps the stronger damage value; it does not stack a separate unlimited DoT instance.
- The Dragon Sword combo counts landed hits by the wielder. The third landed hit applies the heavier bleed to that hit's target and resets the combo.
- The Machete is faster and has a lower chance-based bleed. It is not intended to out-damage the Dragon Sword per strike.
- The Sledgehammer shockwave affects non-player, non-allied mobs around the primary target. It does not damage blocks.
- The Bat is intended as the low-damage starting weapon. Its value is knockback and simple handling, not DPS.
- The Spear's 3D geometry is lengthened 1.75× along its long axis around the hand-grip pivot. The `spear` registry ID is unchanged.
- The Flame Sovereign's Blade remains the rare boss reward; its first-person scale is unchanged from v0.2.1, while its third-person/F5 scale is raised slightly.

## Held model placement

Minecraft holds an item around the model-space origin (8,8,8). Therefore, moving a handle to this pivot is essential; changing only the global scale cannot fix a grip that sits at the blade.

- Machete: runtime geometry shifted +6 model units along Y; the handle now crosses the Y=8 pivot. GUI/ground/fixed translation compensates to keep inventory presentation centred.
- Dragon Sword: runtime geometry shifted +7.2 Y; handle crosses the grip pivot. Display name is now “Китайский меч «Меч Дракона»” / “Chinese Dragon Sword”; item ID `sword2` is unchanged to preserve saved item stacks.
- Bat: runtime geometry shifted +3.5 Y; larger first-/third-person scale and slightly more forward translation.
- Sledgehammer: increased hand/F5 scale and yawed outward so the striking head is more visible.
- Spear: vertical geometry enlarged 1.75× around Y=8, keeping the shaft grip at the hand pivot.
- Flame Sovereign's Blade: first-person scale intentionally unchanged; third-person/F5 scale increased from 0.78 to 0.92.

All values are first-pass tuning based on model geometry and Minecraft display transforms. They must be visually checked in Minecraft 1.20.1 Forge 47.2.0 before claiming a perfect pose; if any hand still clips or looks reversed, refine from a user screenshot.

## v0.2.1 UV rule

Blockbench `.bbmodel` face UVs are pixel coordinates in the source PNG. Minecraft Java item JSON expects UV values in a 0..16 coordinate square irrespective of texture resolution:

- `u_mc = u_blockbench * 16 / texture_width`
- `v_mc = v_blockbench * 16 / texture_height`

The converter and asset validator retain this rule. Run `python tools/validate_assets.py` from the source project root.

## Implementation / networking

Combat, bleeding, cooldowns and abilities are server-authoritative. The bleed tick handler uses persistent entity data and `LivingTickEvent`; there are no client-only damage decisions. Secondary AoE and Flame Wave skip player entities and allies.

Individual skeletal/GeckoLib weapon animations are not included; the project uses vanilla arm swing plus custom particles/sounds.


## v0.2.3 held-pose correction

The v0.2.2 yaw sign was the wrong direction in the player's actual view. The v0.2.3 patch reverses Y rotation in both hands and both held display contexts for Bat, Machete, Chinese Dragon Sword, Spear and Sledgehammer. This turns the weapon's striking side away from the wielder; Flame Sovereign's Blade is left unchanged.

- Bat: first-/third-person Y translation lowered; scale becomes 1.03 first-person and 1.18 third-person.
- Machete and Chinese Dragon Sword: first-/third-person Y translation lowered to seat the existing handle pivots in the palm.
- Spear: all model element Y coordinates are scaled 1.25× around Y=8. Total geometry span grows from 28 to 35 model units; held scale becomes 1.0 first-person and 1.08 third-person.
- No damage, durability, attack speed or ability timing is changed from v0.2.2.

The values pass the automated asset/display validator. They are still provisional until inspected in a live Minecraft 1.20.1 Forge 47.2.0 render, especially both hand sides in first-person and F5.


## v0.2.4 held-pose correction

The v0.2.3 patch used one yaw-sign reversal for several weapons even though their model axes and grip orientations differ. That blanket change is removed.

- Bat: exact v0.2.2 held model/display pose restored.
- Machete: original v0.2.2 held yaw restored; no blanket yaw reversal.
- Dragon Sword: original v0.2.2 geometry and held yaw retained; first-person Y translation is 2.0 and third-person Y translation is 2.05 to seat the grip lower.
- Spear: original v0.2.2 geometry length and held scale restored. The extra 1.25× geometry scaling and larger held scale from v0.2.3 are removed.
- Sledgehammer: original v0.2.2 held yaw restored so its head orientation is not affected by the blanket sign flip.
- Flame Sovereign's Blade: +90° Y rotation applied separately to each held display context. Non-held GUI/ground/fixed transforms remain unchanged.

This is a geometry/display-transform correction only. It must still be inspected in Minecraft 1.20.1 Forge 47.2.0 before claiming the held poses are visually correct.


## v0.2.5 held-pose tuning

All changes apply only to first- and third-person held contexts, except the Spear's model geometry length. GUI, ground and item-frame presentations are preserved.

- Dragon Sword: +180° Y yaw in all held contexts; first-person translation `[±1.13, 1.65, 1.42]`, third-person `[0, 1.7, 1.32]`.
- Machete: +180° Y yaw; first-person translation `[±1.13, 2.85, 1.75]`, third-person `[0, 2.9, 1.45]`.
- Sledgehammer: +8° yaw on right hand and -8° on left hand; held Z translation 1.2 first-person / 1.3 third-person.
- Bat: unchanged yaw/scale; Y lowered to 2.95 first-person / 3.05 third-person; Z moved forward to 2.05 / 1.65.
- Spear: geometry Y coordinates scaled 1.18× around Y=8 (span 33.04 units instead of 28); held scale 0.98 first-person / 1.02 third-person.
- Flame Sovereign's Blade: another +180° Y yaw from v0.2.4; first-person translation `[±0.82, 2.7, 0.65]`; third-person X `-0.22` right hand / `+0.22` left hand, Y=2.75, Z=0.7.

In the item transform, positive Z was reduced to move each item farther forward from the wielder. The new numbers are static pose tuning; confirm the visible blade direction and clipping in the actual game before treating them as final.


## v0.2.6 held-blade straightening

The report was that the Machete drifted toward the right edge and that the three swords leaned sideways instead of standing upright. The v0.2.6 patch sets Y rotation to 0° so the broad blade face points straight forward, clears sideways Z roll to 0°, and applies a modest -12° X pitch.

- Machete: first-person X translation is +0.35 right hand / -0.35 left hand; Y=2.55, Z=1.35. Third-person translation is [0, 2.65, 1.25].
- Dragon Sword: first-person translation is [±0.85, 1.35, 1.2]; third-person is [0, 1.45, 1.15].
- Flame Sovereign's Blade: first-person translation is [±0.72, 2.45, 0.45]; third-person X is -0.10 right / +0.10 left, Y=2.55, Z=0.50.
- Sledgehammer, Bat and Spear are not modified.
- All changed values apply only to first-/third-person held contexts. GUI, ground and item-frame transforms remain unchanged.

Static checks confirm the requested model-transform values. A running Minecraft screenshot is still needed to verify that the pitch sign corresponds to the desired forward lean in the actual render.


## v0.3.0 arena and progression

### Arena selection
- One saved arena rectangle per world, in one dimension; the selected region is an X/Z footprint, not a 3D cuboid.
- Arena Axe right-click stores corner 1; left-click stores corner 2. Selection dimensions must be 8–256 blocks on each horizontal axis.
- The arena state is world-persistent SavedData. The outline is displayed with particles when the second corner is accepted.
- Creeper/other explosion block lists are filtered inside the selected rectangle; the explosions still damage entities.

### Wave director
- Operator starts waves with `/gladiators start`; there must be at least one active player inside the selected arena.
- 10-second intermission after a cleared wave; if nobody is inside when the director is ready to spawn, it waits.
- First 20 waves are a vanilla-hostile roster. Waves 1–3 are zombie/spider basics; 4–9 introduce fast zombies, creepers, skeletons, husks, drowned, strays and cave spiders; 10 is a witch elite; 11–18 introduce pillagers, endermen, vindicators, Ravagers, phantoms; 19 adds blazes; 20 is the Ravager boss wave.
- After wave 20, an endless mixed pool uses Ravagers, Witches, Blazes, Endermen, Vindicators, Phantoms, Creepers and Pillagers.
- Enemy count: `min(32, 4 + wave + min(6, 2 × (players - 1)))`.
- Health multiplier: `1 + min(2.4, (wave - 1) × 0.055)`; damage multiplier: `1 + min(1.7, (wave - 1) × 0.035)`; armour growth begins at wave 6 and movement speed growth at wave 7.
- Fast zombies are tagged from wave 4; armoured zombies from wave 8, upgrading to iron pieces at wave 15.
- Killing the wave-20 Ravager grants the Flame Sovereign's Blade to its credited player.

### Personal economy / shop
- 20 starting coins and the existing Bat renamed “Дубинка” once when the player first enters the arena.
- Coins persist in player persistent data and are copied on death; balances are personal, not shared.
- Kill rewards depend on hostile mob danger: 2 for common hostiles, 3 for cave spiders, 4 for pillagers/blazes/phantoms, 5 for vindicators/piglin brutes, 6 for witches/endermen and 12 for Ravagers. Other Monster types use a capped max-health-based fallback.
- Wave-clear reward: `3 + min(10, floor(wave / 3))` for each tracked participant who is online at completion.
- Shop contains 12 offers. It is opened with `/gladiators shop`; every purchase is checked and charged on the server. Flame Sovereign's Blade is deliberately not sold.
- Admin test command: `/gladiators givecoins <player> <amount>`.

### Remaining limitations after v0.4.1
No lobby/ready-up, multiple-arena manager, configurable prices, custom arena-height boundary or optional third-party mob integrations yet. The v0.4.1 spectator return, custom mob entrances and rebindable shop key have been implemented but still require live single-player, dedicated-server and multiplayer runtime tests.


## v0.4.0 user weapons

| Item | Damage | Attack speed | Durability | Ability |
|---|---:|---:|---:|---|
| Fork | 2.6 | 2.40 | 110 | Very weak free starter; intentionally no extra damage or crowd-control. |
| Blood Emerald Axe | 11.0 | 0.85 | 2,100 | Every third landed hit applies 4 seconds of bleeding (0.65 damage/sec). Right-click forward cleave: 5.5 damage, at most four hostile non-player/non-allied targets, brief Slowness/knockback, 14-second cooldown. |

The axe has more damage per strike than a vanilla diamond axe, but its slower swing keeps its sustained damage restrained. Its new held aura uses crimson dust and emerald particles. The original topor/vilka Blockbench sources and PNGs are kept byte-identical; UVs are converted by the existing 0..16 converter.


## v0.4.1 axe and fork held-pose tuning

- Blood Emerald Axe: first-person Y translation lowered from 2.55 to 1.80, scale increased from 0.92 to 1.02; third-person Y from 2.85 to 2.10, scale from 0.98 to 1.06.
- Fork: first-person Y from 2.35 to 1.55; third-person Y from 2.60 to 1.90. Scale is unchanged.
- Both hand sides are adjusted consistently. GUI, ground and fixed transforms remain unchanged. These values still need visual confirmation in Minecraft 1.20.1 (first-person and F5).
