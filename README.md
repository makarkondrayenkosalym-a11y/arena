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

- [PR #6](https://github.com/makarkondrayenkosalym-a11y/arena/pull/6) merged to `main` as `6433e6710d4de7d872f389deb25f7eb944a6c988`.
- [Main-branch GitHub Actions build](https://github.com/makarkondrayenkosalym-a11y/arena/actions/runs/49613718687) succeeded, including source restore, asset validation, Forge compilation and JAR publication.
- Published files: `dist/Gladiators-latest.jar` and `dist/Gladiators-6433e67.jar`.
- JAR metadata reports version 0.2.6; size 32,570 bytes; SHA-256 `d2a32b50946c80af19c19ab8127e7a6a6a5dc04c74007a8bda0d7d816105923a`.
- The JAR contains all six item models, six textures, both locale files, `mods.toml` and `BleedEffectHandler.class`.
- Static checks confirm all three held swords have X=-12°, Y=0°, Z=0°; live Minecraft first-person/F5 appearance still needs user verification.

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
