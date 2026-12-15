# Gladiators: Endless Arena

**Current milestone:** v0.2.6 — straight, forward-facing held blades  
**Minecraft:** 1.20.1 · **Forge:** 47.2.0 · **Java:** 17

A standalone Forge mod with six custom 3D weapons. Arena selection, endless waves, lobby, personal coins and shop remain future milestones.

## Download

- **[Download Gladiators-latest.jar](dist/Gladiators-latest.jar)** — v0.2.6, published after the main-branch CI build succeeds.
- [Source restore instructions](source/README.md) — restores the unchanged v0.2.2 archive, applies the v0.2.4, v0.2.5 and v0.2.6 pose patches and runs the asset validator.

## v0.2.6 held-blade corrections

The previous versions used a noticeable Z rotation on the swords. In first-person this made the blades lean sideways and, in the Machete's case, pushed the model too far toward the right edge.

- **Machete:** points straight forward (Y=0), removes sideways roll (Z=0), adds a slight forward pitch (X=-12°), moves closer to screen centre, lower and slightly forward.
- **Chinese Dragon Sword:** points straight forward (Y=0), stands upright without sideways roll (Z=0), adds a slight forward pitch (X=-12°), and lowers/centres the handle.
- **Flame Sovereign's Blade:** points straight forward (Y=0), stands upright without sideways roll (Z=0), adds a slight forward pitch (X=-12°), and nudges the model lower and slightly left/forward.
- **Sledgehammer:** untouched; its v0.2.5 pose was reported as acceptable.
- **Bat and Spear:** untouched from v0.2.5.
- Textures, registry IDs, GUI/ground/item-frame transforms, damage and abilities are unchanged.

All three held swords use Y=0 to face straight forward, Z=0 to remove the sideways lean, and X=-12° for a small forward pitch.

## Verification

The build pipeline restores the verified v0.2.2 source archive, applies the three reproducible pose patches in order, validates assets and compiles with Java 17 / Gradle 8.5.

- The six source Blockbench models and PNG textures remain unchanged.
- The validator checks all UVs, model structure, grip pivots and that the three held swords have zero sideways roll and the intended small forward pitch.
- Actual first-person and F5 direction/hand contact still require a live Minecraft 1.20.1 Forge 47.2.0 check.

## Continuation notes

- [HANDOFF](docs/HANDOFF.md)
- [Weapon design and balances](docs/WEAPON_DESIGN.md)
- [Test plan](docs/TEST_PLAN.md)
- [Changelog](CHANGELOG.md)
- [Source restore instructions](source/README.md)
- [v0.2.4 baseline patch](patches/apply_v024_patch.py)
- [v0.2.5 per-weapon patch](patches/apply_v025_patch.py)
- [v0.2.6 straight-blade patch](patches/apply_v026_patch.py)

Item registry IDs are preserved.
