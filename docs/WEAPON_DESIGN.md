# Gladiators — weapon design / v0.2.1

## Source model and texture mapping

| In-game item | Source model | Source texture | Runtime JSON model | Runtime PNG |
|---|---|---|---|---|
| Sword #2 | mech2.bbmodel | china.png | sword2.json | sword2.png |
| Machete | ma4ete.bbmodel | ma4ete.png | machete.json | machete.png |
| Sledgehammer | kyvalda.bbmodel | kyvalda.png | sledgehammer.json | sledgehammer.png |
| Bat | bita.bbmodel | bita.png | bat.json | bat.png |
| Spear | kope.bbmodel | kope.png | spear.json | spear.png |
| Flame Sovereign's Blade | mechboss.bbmodel | mechboss.png | flame_boss_sword.json | flame_boss_sword.png |

The separate mechboss.png exactly matches the PNG embedded in mechboss.bbmodel (SHA-256 5c4d0e1c78e9c3020a284c3949714091c08cda706b53f31de55d3329225d6c29). Original inputs are preserved unchanged.

## Balance and mechanics

| Item ID | Damage | Speed | Reach bonus | Durability | Mechanics |
|---|---:|---:|---:|---:|---|
| sword2 | 8.0 | 1.60 | 0 | 1,500 | Every fourth hit grants Speed I to wielder for 40 ticks. |
| machete | 6.5 | 2.00 | 0 | 520 | 18% Poison I chance for 40 ticks. |
| sledgehammer | 13.0 | 0.55 | 0 | 720 | 5.2 splash damage within 2.65 blocks of primary target; excludes players and allies. |
| bat | 7.5 | 1.25 | 0 | 360 | Strong knockback + impact dust/critical particles. |
| spear | 5.25 | 0.85 | +1.6 | 600 | Forge ENTITY_REACH attribute; Slowness I for 16 ticks. |
| flame_boss_sword | 11.0 | 1.15 | 0 | 3,200 | Held ember aura; 4-second burn on hit; every third hit triggers 4 AoE damage within 2.8 blocks; finisher heals 1 HP; right-click Flame Wave deals 7 damage up to 8 blocks, max 8 targets, 14-second cooldown. |

These are final player attribute totals including vanilla base values. They are initial balance targets and should be play-tested. The boss blade is expected to be a rare boss reward and is intentionally stronger than the other weapons.

## Multiplayer / friendly-fire rules

All custom hit damage is applied on the logical server. Particles and sounds are sent through ServerLevel. Secondary damage and the flame wave exclude players and entities allied to the attacker. The flame wave caps hits at eight living entities and tracks UUIDs within a cast to avoid multiple hits on one target.

## Model handling

- Original Blockbench source files are never overwritten by conversion.
- Runtime models are in src/main/resources/assets/gladiators/models/item/.
- Runtime textures are in src/main/resources/assets/gladiators/textures/item/.
- The Blockbench conversion helper supports cuboids with zero or one rotated axis; multi-axis rotated meshes/groups need a dedicated exporter/renderer.
- The boss model has 17 cuboids and four one-axis rotations. Coordinates are scaled to fit vanilla item-model bounds while face UVs remain the original UV rectangles.
- Current GUI/hand display transforms are a first pass. Do not describe them as visually verified until inspected in Minecraft.

## Explicitly not included yet

Arena Wand, arena saved data, waves, lobby, player spectator/respawn, coins, shop, prices, optional mob-mod integrations, boss enemy encounter and custom skeletal weapon animations.


## v0.2.1 — UV and held-display correction

Blockbench stores face UVs in source texture pixels. Minecraft Java item JSON always expects UV values in a 0..16 coordinate space, independent of texture dimensions. For each face UV edge use:

- `u_mc = u_blockbench * 16 / texture_width`
- `v_mc = v_blockbench * 16 / texture_height`

This halves UV edge values for the 32×32 Dragon Sword, Sledgehammer, Spear and Flame Sovereign's Blade atlases. The 16×16 Machete and Bat UV values remain numerically identical. All six runtime JSONs were regenerated from original Blockbench face records; all six runtime PNGs are byte-identical to their source PNGs.

Bat and Machete display scales were enlarged in GUI, ground, fixed, first-person and third-person contexts. Machete first-person Z cant was inverted from +25° to -25°, and third-person cant set to -25° to remove the screen-left tilt.

Run `python tools/validate_assets.py` from the source project root to verify all source/runtime PNGs, cuboids and UV rectangles. In-game verification still requires screenshots from Minecraft.
