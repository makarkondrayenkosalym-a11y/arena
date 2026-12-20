## Current development update — v0.4.7 (PR #15)

The v0.4.7 branch adds staged wave attacks: an opening group of 3–6 enemies, then groups of up to four reinforcements every eight seconds. Pending spawn count, delay and roster index are saved in ArenaSavedData; the director must not mark a wave complete while reinforcements are queued. Every fifth wave is a challenge event with two extra enemies, two extra completion coins and glowing elite champions. Events are named and warned about during the intermission. If a batch cannot find safe positions, it is retried rather than discarded.

PR #15 targets main and is not yet a published release. CI compilation and static validators must pass before merge. Live Minecraft tests (single player, dedicated server and two-player multiplayer) are still required, especially: reinforcement persistence after a server restart, team wipe during the queued-spawn timer, no false wave clear, and each special-wave event. The v0.4.6 weapon and shop changes remain in main.

## Repository / technical baseline

- GitHub: https://github.com/makarkondrayenkosalym-a11y/arena
- Default branch: main
- Current main release: v0.4.6 (PR #14 merged as a678f181e033aad7a526ac191f065c7740510d49). Development branch: feature/v0.4.7-wave-gameplay (PR #15).
- Minecraft 1.20.1 / Forge 47.2.0 / Java 17
- Mod ID: gladiators
- Latest main build: #50606230452 succeeded. Latest main JAR: dist/Gladiators-latest.jar, version 0.4.6, size 97,793 bytes, SHA-256 fd420430617c1d317f4ee85ceeb07f737db748071e017a9bdb1dceaedae5103b.
- v0.4.7 is not published until PR #15 is merged and its main build succeeds.

# HANDOFF — Gladiators: Endless Arena

Read this document plus WEAPON_DESIGN.md and TEST_PLAN.md before changing the project. This is the continuation contract for another ChatGPT/AI/developer. Do not ask the user to repeat the decisions below.

## Repository / technical baseline

- GitHub: https://github.com/makarkondrayenkosalym-a11y/arena
- Default branch: main
- Historical baseline: v0.4.2 (PR #10); superseded by v0.4.6 on main. Previous release: v0.4.1, merged as 4ae770627bc4a0a208831df69d537bb6ad2451f3.
- Minecraft 1.20.1 / Forge 47.2.0 / Java 17
- Mod ID: gladiators
- Java package: com.makarkondrayenkosalym.gladiators
- Current milestone: persistent X/Z arena selection, custom mob entrances, saved player return point, spectator/inventory recovery, team-wipe retry, personal coins and a three-tab shop. Lobby/ready-up, multiple arenas and full match lifecycle remain future work.
- Historical v0.4.2 JAR details are retained below for reference; the active main JAR is v0.4.6 as recorded above.
- v0.2.1 merge commit: `618d822e2e621b494c0d79cafb8154124b3b4893`
- v0.2.2 merge commit: `91c575e5c7793794d4159118a48b902c80051128`
- v0.2.2 JAR publication commit: `5449fa421a95af5f69d271965cc5bc1f419099e4`
- v0.2.3 merge commit: `7a921834292609be5afb6ccb6044e299afacf2f5`
- v0.2.3 JAR publication commit: `2afff4b6174e8a5c821ea29bb2cff42a8d0f350f`

## Decisions confirmed by the user

- Theme: mixed historical gladiator arena + fantasy.
- Planned optional mob integrations: Alex's Mobs, Born in Chaos, Mowzie's Mobs, L_Ender's Cataclysm. These must be optional dependencies; absence of one must not crash the mod. Only explicitly whitelisted entity types may be selected for waves; do not automatically spawn every mob from those mods.
- Mode: server-first multiplayer, also compatible with single player.
- Waves: endless.
- Shop: between waves, opened with a key.
- Economy: each player has personal coins.
- Death: player becomes spectator and returns with the next wave.
- Destruction: only bosses may break a limited/configurable safe set of blocks; ordinary mobs do not grief.
- Match start: either admin command or self-ready lobby flow.
- Arena selection: custom wand; right-click first corner and left-click second corner; persist region to world; particle visualization; up to 16 mob spawn points and one spectator location. Separate lobby and multiple arenas remain future work.
- Weapon theme: all requested options — medieval/historical, fantasy/magic and modern firearms. The present weapon package covers melee/fantasy only.

## User-provided weapon model inventory

Keep all original Blockbench files and textures byte-for-byte unchanged in docs/models/source:

1. mech2.bbmodel + china.png → Sword #2 (item ID sword2).
2. ma4ete.bbmodel + ma4ete.png → Machete (machete).
3. kyvalda.bbmodel + kyvalda.png → Sledgehammer (sledgehammer).
4. bita.bbmodel + bita.png → Bat (bat).
5. kope.bbmodel + kope.png → Spear (spear).
6. mechboss.bbmodel + mechboss.png → Flame Sovereign's Blade (flame_boss_sword).

The sixth pair was uploaded 2026-12-15. The separate mechboss.png is byte-identical to the embedded PNG in the Blockbench file; SHA-256: 5c4d0e1c78e9c3020a284c3949714091c08cda706b53f31de55d3329225d6c29.

Runtime JSON model/texture files live under src/main/resources/assets/gladiators/. The helper tools/convert_blockbench_item.py converts simple cuboids and single-axis rotations while preserving per-face UVs. Keep source originals unchanged. The new boss sword model has 17 cuboids, including four single-axis rotated elements, scaled to fit vanilla item-model coordinates.

## Previous weapons in v0.2.1 (historical baseline)

| Item | Final damage | Attack speed | Durability | Special behavior |
|---|---:|---:|---:|---|
| Sword #2 | 8.0 | 1.60 | 1,500 | Every fourth hit grants Speed I for 2 seconds. |
| Machete | 6.5 | 2.00 | 520 | 18% chance for Poison I for 2 seconds. |
| Sledgehammer | 13.0 | 0.55 | 720 | 5.2 splash damage within 2.65 blocks of main target; excludes players/allies. |
| Bat | 7.5 | 1.25 | 360 | Strong knockback and dust feedback. |
| Spear | 5.25 | 0.85 | 600 | +1.6 entity reach; Slowness I for 16 ticks. |
| Flame Sovereign's Blade | 11.0 | 1.15 | 3,200 | Held ember aura; on-hit burn 4 s; every third hit 4 AoE damage within 2.8 blocks; finisher heals 1 HP; right-click Flame Wave deals 7 damage up to 8 blocks to at most 8 targets; 14 s cooldown. |

Damage/speed values are final player attribute totals including vanilla base values. Boss sword ability and secondary AoE skip other players and allied entities. All custom damage runs on the logical server; particles and sounds are sent to clients.

## Current v0.2.2 weapon balance

Damage and attack speed are final player attribute totals including vanilla base values.

| Item | Damage | Attack speed | Durability | Special behavior |
|---|---:|---:|---:|---|
| Bat | 4.5 | 1.55 | 300 | Starter weapon; strong knockback and dust feedback. |
| Machete | 5.2 | 2.10 | 500 | 22% chance to apply bleed for 60 ticks, 0.5 damage each second. |
| Chinese Dragon Sword | 7.0 | 1.65 | 1,400 | Every third landed hit applies bleed for 80 ticks, 0.75 damage each second. Registry ID remains `sword2`. |
| Spear | 5.8 | 0.90 | 650 | +2.2 entity reach; Slowness I for 24 ticks. |
| Sledgehammer | 10.5 | 0.65 | 800 | Main hit plus 3.2 splash damage within 2.4 blocks; secondary mobs get knockback and Slowness for 30 ticks. Players/allies excluded. |
| Flame Sovereign's Blade | 10.5 | 1.10 | 3,200 | 4-second burn; every third hit 3 AoE damage within 2.5 blocks; finisher heals 1 HP; Flame Wave deals 6 damage up to 8 blocks to at most 6 mobs; 16-second cooldown. |

## v0.2.2 held model placement

- Machete: runtime geometry shifted +6 model units along Y; its handle crosses the item-model grip pivot at Y=8.
- Chinese Dragon Sword: geometry shifted +7.2 Y; hilt/handle is brought to the grip pivot. Display name is “Китайский меч «Меч Дракона»” / “Chinese Dragon Sword”; registry ID `sword2` remains unchanged.
- Bat: runtime geometry shifted +3.5 Y; larger in hand and moved slightly forward.
- Sledgehammer: enlarged in hand and yawed outward so its striking head faces away from the player.
- Spear: geometry lengthened by 1.75× around the grip point; reach bonus increased to +2.2.
- Flame Sovereign's Blade: first-person size remains unchanged; F5/third-person size increased to 0.92.

These hand positions are geometry- and transform-based first-pass values; they have not been verified in a live Minecraft render. Ask the user to test both first-person and F5 before claiming a perfect pose.

## v0.2.2 abilities

- Machete: chance-based bleeding (22%, 60 ticks, 0.5 damage per second).
- Dragon Sword: every third landed hit applies stronger bleeding (80 ticks, 0.75 damage per second).
- Bleeding is applied on the server and refreshes rather than adding an unlimited stack of DoT effects.
- Sledgehammer: secondary splash, knockback and brief Slowness to non-player, non-allied mobs around the primary target; no block damage.
- Bat: intentionally low starter damage, with strong knockback as its identity.
- Flame Wave: 6 damage, 8-block range, maximum 6 targets and 16-second cooldown.

## v0.2.3 follow-up correction\n\n- The user reported that the v0.2.2 held yaw was reversed: the striking face pointed back toward the wielder. The correction reverses Y-yaw signs for Bat, Machete, Chinese Dragon Sword, Spear and Sledgehammer in first-/third-person and left-/right-hand contexts.\n- Bat: first- and third-person display Y translation lowered; scale increased to 1.03 first-person / 1.18 third-person.\n- Machete and Chinese Dragon Sword: first- and third-person display Y translation lowered by 0.6 units, preserving model-space grip pivots.\n- Spear: geometry lengthened another 1.25× around Y=8 (current total span 35 model units); held scale increased to 1.0 first-person / 1.08 third-person.\n- Flame Sovereign's Blade was deliberately left unchanged. Combat stats and ability timings stay as v0.2.2.\n- `patches/apply_v023_patch.py` applies the correction to the unchanged v0.2.2 archive. Both restore scripts and CI run the patch and then execute the asset validator.\n\n## v0.3.0 arena/waves/economy implementation — PR #7

- Branch: `feature/v0.3.0-arena-waves-shop`
- PR: https://github.com/makarkondrayenkosalym-a11y/arena/pull/7 (merged).
- Source archive remains the verified v0.2.2 archive; CI restores it, applies v0.2.4/v0.2.5/v0.2.6, then `patches/apply_v030_patch.py` and `patches/apply_v030a_patch.py`.
- The v0.3.0 bundle adds 12 Java classes/files/updates and resources: ArenaAxeItem, ArenaSavedData, ArenaEvents, ArenaCommands, ArenaWaveManager, CoinEconomy, ModMenus, ShopMenu, ShopScreen, ClientModEvents, ModItems update, GladiatorsMod update, two locale files, axe model, feature validator and `gradle.properties`.
- Arena: one SavedData selection per world, X/Z rectangle, 8×8 minimum and 256×256 maximum; corner 1 via right-click, corner 2 via left-click; same dimension. Outline particles after selection.
- Commands: `/gladiators help`, `wand`, `arena info`, `arena clear`, `start`, `stop`, `status`, `shop`, `coins`, `givecoins <player> <amount>`.
- Wave system: server-side endless waves, 10-second intermission, wait if no active player is in the region. Wave mob counts are saved and IDs tracked.
- Roster: waves 1–20 are vanilla hostile mobs; after 20 a harder mixed pool continues. See README/WEAPON_DESIGN for roster and scaling.
- Economy: per-player persistent balances; 20 starting coins and Bat named “Дубинка” once at first arena entry. Kill coins 2–12 depending on hostile type/danger; wave reward `3 + min(10, floor(wave/3))` for online tracked participants.
- Shop: 12 server-validated offers; open with `/gladiators shop`. Current prices in README. Flame Sovereign's Blade is a wave-20 Ravager reward, not a shop item.
- Explosion block destruction is disabled in the selected region; entity damage still applies.
- Follow-up patch tightens spawn-distance rule for 8×8 regions and makes the wave-20 sword reward server-side.
- New static validator: `tools/validate_arena_features.py`.
- PR CI run #49621600409 and main CI run #49622190059 both succeeded. Main build restored the bundle, applied all patches, ran both validators, compiled Forge, uploaded the artifact and published the v0.3.0 JAR. Live runtime testing remains pending.

### v0.3.0 main-branch release verification

- PR #7 merge commit: `5a1780db303b274ac6184f53b6e5433079b99193`.
- Main build: https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49622190059 (success).
- JAR publication commit: `82636db3dbac6758cd7b92a94cd9118d499f0097`.
- Published files: `dist/Gladiators-latest.jar` and `dist/Gladiators-5a1780d.jar`.
- Main JAR version: 0.3.0; size: 72,397 bytes.
- Main JAR SHA-256: `7ce87c0f8fb7dc560c7f95406415ada9d5c10d137294035482d66e99a23bb6ea`.
- Verified `mods.toml`, six original weapon models, Arena Axe model and arena/economy/shop Java classes in the main-branch artifact.
- Source/assets and static feature validators passed; Forge compile completed successfully.
- No live Minecraft single-player, dedicated server or multiplayer runtime test has been completed.

### v0.3.0 PR build verification

- PR: https://github.com/makarkondrayenkosalym-a11y/arena/pull/7
- PR head SHA: `80d7a06a53d87c1b02fe2ce36993d1dfd36eabb8`
- GitHub Actions run: https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49621600409
- Result: success for archive restore, v0.2.4/v0.2.5/v0.2.6 patch sequence, v0.3.0 bundle restore, v0.3.0a follow-up, asset validator, arena validator, Java 17, Gradle 8.5, Forge compile and artifact upload.
- PR artifact: `gladiators-0.3.0.jar`, 72,397 bytes; SHA-256 `5676a2db5c535dff04a487947ce09acbaaac8ac0e3e4b658e1a6d7d272b45c3c`.
- `mods.toml` reports mod ID `gladiators`, version `0.3.0`, Minecraft 1.20.1 and Forge 47+.
- JAR inventory check confirms Arena Axe item model, the six existing weapon models and classes for ArenaCommands, ArenaEvents, ArenaSavedData, ArenaWaveManager, ArenaAxeItem, ShopMenu and ShopScreen.
- Gradle reports an existing deprecated API usage in `GladiatorWeaponItem.java`; compilation still succeeds. Node 20/deprecated action warnings are from GitHub runner/action runtime, not compile errors.
- Main-branch merge/publish and live Minecraft test remain pending.

### Exact v0.3.0 paths
- `arena/ArenaSavedData.java`: world-persistent arena bounds and wave state.
- `item/ArenaAxeItem.java`: two-corner selection item.
- `arena/ArenaEvents.java`: second-corner click, mob kills/coins, clone persistence, explosion protection, boss sword reward.
- `arena/ArenaCommands.java`: Brigadier commands and permissions.
- `arena/ArenaWaveManager.java`: server tick manager, mob selection/scaling/spawn tracking/intermission.
- `economy/CoinEconomy.java`: personal persistent balance and reward values.
- `menu/ModMenus.java`, `menu/ShopMenu.java`, `menu/ShopScreen.java`, `menu/ClientModEvents.java`: custom shop UI and purchase server logic.
- `registry/ModItems.java`: adds Arena Axe, retains six existing weapons.

## v0.2.6 implementation — merged PR #6

- Branch: `feature/v0.2.6-straight-forward-blades`
- The source archive remains the verified, unchanged v0.2.2 archive. CI applies v0.2.4, v0.2.5 and v0.2.6 patch scripts in sequence.
- Machete, Dragon Sword and Flame Sovereign's Blade held display transforms have rotation X=-12°, Y=0° and Z=0° in both hands and first-/third-person.
- Machete first-person X translation is reduced to ±0.35 to prevent its rightward screen clipping; it is lowered and moved slightly forward.
- Dragon Sword is lowered/centred; Flame Sovereign's Blade is slightly lowered and shifted left/forward.
- Sledgehammer, Bat and Spear remain unchanged from v0.2.5.
- GUI/ground/item-frame transforms, textures, item registry IDs and combat stats remain unchanged.
- Local patch simulation on a fresh v0.2.2 archive, v0.2.4 + v0.2.5 + v0.2.6 application, and complete asset validator all passed.
- PR #6 and main-branch CI build `49613718687` succeeded, including model validation, Forge compilation and JAR publication. Live Minecraft visual test remains pending.

## Current v0.2.6 build status

**Main-branch build succeeded:** https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49613718687

- PR #6 merged as `6433e6710d4de7d872f389deb25f7eb944a6c988`.
- JAR publication commit: `87cc6de0d9dc913a5d6cb300ad504951080b41ec`.
- Verified v0.2.2 source archive restore, v0.2.4 + v0.2.5 + v0.2.6 patch sequence and asset validator: success.
- Java 17 / Gradle 8.5 setup and ForgeGradle build: success.
- Workflow artifact upload and publication to `dist/`: success.
- Published files: `dist/Gladiators-latest.jar` and `dist/Gladiators-6433e67.jar`.
- JAR version: 0.2.6; size: 32,570 bytes.
- JAR SHA-256: `d2a32b50946c80af19c19ab8127e7a6a6a5dc04c74007a8bda0d7d816105923a`.
- JAR contains all six item models and textures, both locales, `mods.toml` and `BleedEffectHandler.class`.
- Static checks: Machete, Dragon Sword and Flame Sovereign's Blade held transforms have X=-12°, Y=0°, Z=0°; Sledgehammer, Bat and Spear are unchanged from v0.2.5.
- **Not yet runtime-tested in a live Minecraft client.** First-person/F5 facing, grip and clipping still need user verification.

## v0.2.5 implementation — merged PR #5

- Branch: `feature/v0.2.5-final-weapon-poses`
- The source archive remains the verified, unchanged v0.2.2 archive. CI applies v0.2.4 and v0.2.5 patch scripts in sequence.
- Dragon Sword and Machete receive separate +180° held Y rotations, and both are lowered/moved forward.
- Sledgehammer gets a small mirrored 8° yaw adjustment and a forward Z translation.
- Bat keeps its existing yaw/scale and is moved slightly forward and down.
- Spear geometry is lengthened 18% around Y=8 (span 33.04 units) and held scale becomes 0.98 FP / 1.02 TP.
- Flame Sovereign's Blade receives another +180° held yaw from v0.2.4 and is shifted left/down/forward.
- Non-held GUI/ground/fixed transforms, registry IDs, textures and combat values remain unchanged.
- Local patch simulation and PR/main CI builds passed all exact-transform assertions, asset validation and Forge compilation.
- Live Minecraft first-person/F5 screenshots still required.

## Current v0.2.5 build status

**Main-branch build succeeded:** https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49610781344

- PR #5 merged as `3fec4ab5ce915276fba776388b6e52f5336aee2f`.
- JAR publication commit: `44b36cc68d611fb330afc5abae88ebf65cef22f8`.
- Verified v0.2.2 source archive restore, v0.2.4 + v0.2.5 patch sequence and asset validator: success.
- Java 17 / Gradle 8.5 setup and ForgeGradle build: success.
- Workflow artifact upload and publication to `dist/`: success.
- Published files: `dist/Gladiators-latest.jar` and `dist/Gladiators-3fec4ab.jar`.
- JAR version: 0.2.5; size: 32,612 bytes.
- JAR SHA-256: `307c4043f9a538f316e047e9e7dc6aed00937a505c72252ab5582b19f38aa931`.
- All six item model JSONs and six textures are present. Textures are byte-identical to v0.2.4; non-held GUI/ground/fixed transforms remain unchanged.
- Spear Y span is 33.04 model units around Y=8; first-person scale is 0.98 and third-person scale is 1.02.
- **Not yet runtime-tested in a live Minecraft client.** Weapon facing, hand contact and on-screen clipping need user screenshots from first-person and F5.

## v0.2.4 implementation — merged PR #4

- Branch: `feature/v0.2.4-per-weapon-poses`
- PR: https://github.com/makarkondrayenkosalym-a11y/arena/pull/4
- The source archive is still the verified, unchanged v0.2.2 archive. CI applies `patches/apply_v024_patch.py` after extraction.
- Bat is restored exactly to its v0.2.2 model/display pose.
- Machete, Spear and Sledgehammer retain the v0.2.2 per-model yaw. The blanket yaw sign reversal from v0.2.3 is not applied.
- Spear returns to its v0.2.2 geometry length and held scale. The extra 1.25× stretch and scale boost from v0.2.3 are removed.
- Dragon Sword retains its v0.2.2 geometry and facing, with first-person held Y translation set to 2.0 and third-person to 2.05.
- Flame Sovereign's Blade receives a separate +90° Y rotation in all held contexts; non-held GUI/ground/fixed transforms are unchanged.
- No combat stats, durability or ability timings changed.
- PR #4 and the main-branch Java 17 / Gradle 8.5 build both succeeded. The JAR was published to `dist/`. Live in-game screenshots remain pending.

## Current v0.2.4 build status

**Main-branch build #16 succeeded:** https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49607319137

- PR #4 merged as `d829dbb1b67bd6bf8871e6714d0fd5ab22eba861`.
- JAR publication commit: `e9c31d0d19720b441a5c96d75ddd37d58941e7e7`.
- Archive restore, v0.2.4 patch application and asset validator: success.
- Java 17 / Gradle 8.5 setup and ForgeGradle build: success.
- Workflow artifact upload and publication to `dist/`: success.
- Published files: `dist/Gladiators-latest.jar` and `dist/Gladiators-d829dbb.jar`.
- JAR version: 0.2.4; size: 32,586 bytes.
- JAR SHA-256: `329978cc619ac948c5d5ac51ce388e6b4c6c902827f5549c503f3c9933865d08`.
- JAR includes all six item model JSONs and textures, `en_us.json`, `ru_ru.json`, `mods.toml` and `BleedEffectHandler.class`.
- Static model inspection confirms Spear Y span is 28 model units, held scale is restored to v0.2.2, Dragon Sword held Y translation is 2.0 first-person / 2.05 third-person, and Flame Sovereign's Blade Y rotation received +90 degrees.
- Bat, Machete, Spear and Sledgehammer runtime model JSONs are restored from the unchanged v0.2.2 archive. The original Blockbench files and PNGs remain unchanged.
- **Not yet runtime-tested in a live Minecraft client.** First-person / F5 aim, hand contact and actual screen clipping must still be checked in-game.

## Previous v0.2.3 build status

**GitHub Actions build #15 succeeded on main.** https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49605354023

- PR #3 merged as `7a921834292609be5afb6ccb6044e299afacf2f5`.
- JAR publication commit: `2afff4b6174e8a5c821ea29bb2cff42a8d0f350f`.
- Archive restore, v0.2.3 patch application and asset validator: success.
- Java 17 and Gradle 8.5 setup: success.
- ForgeGradle build: success.
- Workflow artifact upload and publication to `dist/`: success.
- Published files: `dist/Gladiators-latest.jar` and `dist/Gladiators-7a92183.jar`.
- JAR version: 0.2.3; size: 32,593 bytes.
- JAR SHA-256: `dc014e7c6fea6508c65e900b5da587274360881a29fc865490975bd6a6cd79b2`.
- JAR contains all six item model JSONs, six textures, both locale files, mod metadata and `BleedEffectHandler.class`.
- All model UV coordinates remain in Minecraft's 0..16 range; the v0.2.3 held-pose validator passes.
- The underlying source archive is still v0.2.2 and retains SHA-256 `39c2862563c69c40b2fd0758495f5d226c819dcd386eb5ef090c9306ed6812ff`; the reproducible patch `patches/apply_v023_patch.py` generates the v0.2.3 source tree on restore and in CI.

**Important:** compilation and asset/archive checks are green, but no real Minecraft client/server play test has been performed. Visual held direction, hand contact, bleed combat and multiplayer need user verification. Do not describe the poses as visually perfect until screenshots from the actual game confirm them.

## Build and verification status

**GitHub Actions build #13 succeeded on main.** https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49601872481

- v0.2.2 merge commit: `91c575e5c7793794d4159118a48b902c80051128`.
- JAR publication commit: `5449fa421a95af5f69d271965cc5bc1f419099e4`.
- Source restore and SHA-256 check: success.
- Asset validator: success for all six original/runtime model and texture pairs, grip pivots and display assertions.
- Java 17 and Gradle 8.5 setup: success.
- ForgeGradle build: success.
- Workflow artifact upload and publication to `dist/`: success.
- Published files: `dist/Gladiators-latest.jar` and `dist/Gladiators-91c575e.jar`.
- Published JAR size: 32,586 bytes.
- Published JAR SHA-256: `f053f99340ce1aea84cb0d2b19e5a223a090b45ad6289612fa2b2ce75b9a970e`.
- JAR metadata reports version 0.2.2. It contains all 6 item model JSONs, 6 item textures, `en_us.json`, `ru_ru.json`, `mods.toml`, `pack.mcmeta` and `BleedEffectHandler.class`.
- Every UV value in the six item model JSONs is inside the Minecraft 0..16 range.
- Source archive SHA-256: `39c2862563c69c40b2fd0758495f5d226c819dcd386eb5ef090c9306ed6812ff`.

**Important:** compilation and asset/archive checks are green, but no real Minecraft client/server play test has been performed. Visual hand grips, first-/third-person rendering, bleed combat and multiplayer need user verification. Do not describe the poses as visually perfect until screenshots from the actual game confirm them.

GitHub publishes:
- `dist/Gladiators-latest.jar`
- `dist/Gladiators-91c575e.jar`

## GitHub Actions behavior

The root workflow verifies the archive SHA, restores the Forge project, runs `tools/validate_assets.py`, builds with Temurin Java 17 and Gradle 8.5, uploads a workflow artifact, and commits the latest JAR plus a short-SHA copy to main. It ignores `dist/**` pushes to prevent an infinite loop.

## Next milestones

1. Test the six models in inventory, hotbar, GUI, ground, fixed, first-person and third-person, both hands. Adjust display transforms only after inspecting the actual game render.
2. Test combat balance and multiplayer synchronization; verify no duplicate hits from Flame Wave and no player/allied friendly fire.
3. Add a lobby/ready-up flow and support for multiple arenas.
4. Add optional integrations for the user-selected mob mods, with a whitelist and graceful absence handling.
5. Add configurable arena height, boss-only block destruction and an admin price/config editor.
6. Expand boss encounters/rewards, records/achievements and optional custom skeletal animations.
7. Test 2–4 players on a dedicated Forge server, including death/return flow and spectators changing dimensions.

## Development rules

- Continue version numbering; do not reset to 0.1.0.
- Do not replace/reformat user's original Blockbench models or textures.
- Work on feature branches; do not force-push or rewrite main.
- Optional mob mods must not become hard dependencies.
- Server-authoritative for waves, personal coins, damage and abilities.
- Every handoff must state version, branch, commit/PR, changed files, build result, artifact path, runtime test status and remaining tasks.


## v0.2.1 UV correction — historical

- The previous exporter copied Blockbench UV pixel values directly. Minecraft item JSON UVs always use a 0..16 square regardless of PNG resolution; 32×32 atlases therefore needed their UV edges scaled by 16/texture width and 16/texture height.
- Rebuilt all six runtime model UVs from their original Blockbench face data. Original PNGs were preserved byte-for-byte; no repaint/resizing.
- Enlarged Bat and Machete display transforms. Machete first-person Z cant changed from +25° to -25°, third-person cant tuned to -25°.
- Updated tools/convert_blockbench_item.py for correct UV normalization and added tools/validate_assets.py. Run `python tools/validate_assets.py`; all six source/runtime model pairs pass.
- No Java combat stats, weapon abilities, or damage logic changed.
- v0.2.1 CI build is green on main (run #8). In-game rendering still needs verification. Compile green is not the same as visual runtime testing.


## v0.2.2 implementation files

- `src/main/java/com/makarkondrayenkosalym/gladiators/item/GladiatorWeaponItem.java`: weapon attributes and abilities.
- `src/main/java/com/makarkondrayenkosalym/gladiators/item/BleedEffectHandler.java`: server-authoritative bleeding tick handler.
- `src/main/java/com/makarkondrayenkosalym/gladiators/registry/ModItems.java`: stable registry IDs.
- `src/main/resources/assets/gladiators/models/item/*.json`: geometry, grip pivots and per-context display transforms.
- `src/main/resources/assets/gladiators/lang/ru_ru.json` and `en_us.json`: Chinese Dragon Sword name and ability tooltips.


## v0.4.1 implementation — PR #9

- `ArenaSavedData`: stores up to 16 mob entrances and a spectator viewpoint in world SavedData. Changing or clearing the arena clears these markers.
- `ArenaEvents`: rejects LMB before RMB, shows border and markers, sends eliminated participants to spectator mode in the arena dimension.
- `ArenaCommands`: `arena show`, `addspawn`, `clearspawns`, `setspectator`, expanded `info/help`; shop is intermission-gated.
- `ArenaWaveManager`: uses custom entrances first with a fallback inside the X/Z rectangle; spectators return with full health/food when the next wave starts.
- `ShopMenu` / `ShopScreen`: three categories, server-validated purchases and all 14 offers. Rebindable default B shop key.
- `ShopKeybinds` / `ShopKeybindTickHandler`: sends the standard server shop command.
- Blood Emerald Axe: first-person Y=1.80, scale=1.02; third-person Y=2.10, scale=1.06. Fork: first-person Y=1.55; third-person Y=1.90. GUI/ground/fixed transforms retained.
- The v0.4.1 source patch is applied after v0.4.0 from the existing verified source archive; original source `.bbmodel` and PNG assets remain unchanged.
- Live Forge client/server and multiplayer tests are still required.


## v0.4.2 implementation — PR #10 (merged)

- Creative inventory: Blood Emerald Axe (blood_emerald_axe) moves from Combat to the ordinary Items/Ingredients tab. Arena Axe remains in Tools & Utilities.
- ArenaSavedData: persists a safe player return position and a retry-current-wave flag; adds indexed mob spawn point removal.
- ArenaCommands: adds arena setplayer and arena removespawn <number>; validates safe floor/air/fluid state for the player return location; info and particle preview include that marker.
- ArenaWaveManager: restores eliminated participants before manual arena restarts; restores their saved game mode, complete inventory and selected hotbar slot at the configured or automatically selected safe return location; uses marked mob gates only near their marked floor height and requires safe floor/air/fluid conditions.
- Team wipe: if all online participants are eliminated and live wave mobs remain for five seconds, removes tracked mobs and retries the same wave after the intermission without the wave-clear payout. When no mobs remain, normal wave completion and payout still apply.
- ArenaEvents: snapshots player inventory/game mode on elimination, suppresses item drops, sends them to spectator mode, recovers the spectator state on reconnect and restores saved equipment if the arena is stopped.
- ShopMenu: verifies the wave lock again on the server at the time of purchase, preventing a pre-opened shop screen from buying during a wave.
- Original Blockbench source models, user textures, weapon IDs and held transforms are not changed by v0.4.2.
- PR #10 CI build #49739051891 succeeded; main build #49739203111 succeeded and published the JAR. No live Minecraft runtime playtest has been performed yet; compilation does not prove runtime behavior.
