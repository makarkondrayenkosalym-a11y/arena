# Source archive

The original v0.2.2 Forge project archive remains unchanged, including the user-provided Blockbench assets and textures. The build pipeline restores it and applies the reproducible patches in order: v0.2.4, v0.2.5, v0.2.6, then the v0.3.0 arena feature bundle, its follow-up patch, and the v0.4.0 weapon patch.

## Restore on Windows (PowerShell)

From the repository root:

```powershell
./scripts/restore-source.ps1
```

## Restore on Linux / macOS / Git Bash

```bash
bash scripts/restore-source.sh
```

Both scripts reconstruct and verify the base v0.2.2 archive, apply the held-pose corrections, restore the v0.3.0 arena/economy/shop bundle, then apply `patches/apply_v040_patch.py` using `patches/user_assets/`, followed by `patches/apply_v041_patch.py` and the Forge 1.20.1 compatibility patch `patches/apply_v041a_compilefix.py`, then the v0.4.2 arena lifecycle patch `patches/apply_v042_patch.py` and its validator persistence fix `patches/apply_v042b_validator_fix.py`, followed by the v0.4.3–v0.4.6 weapon, spawn, shop and held-pose patches. Both validators run after conversion. The resulting `project/` directory is version 0.4.6.

## Source archive integrity

- Base archive version: 0.2.2
- Resulting source version: 0.4.2
- Minecraft: 1.20.1
- Forge: 47.2.0
- Java: 17
- Base archive: `Gladiators-Source-v0.2.2.tar.xz`
- Base archive SHA-256: `39c2862563c69c40b2fd0758495f5d226c819dcd386eb5ef090c9306ed6812ff`
- v0.3.0 source bundle SHA-256: `b21f9c6a7e8de2708db4dd6942dbd64a84165d9de6b4832241bd1b1e7a68d223`

Original weapon Blockbench sources, textures, item registry IDs and the existing six weapon models are not replaced. The new arena axe model reuses Minecraft's vanilla golden-axe texture.

## Feature bundle and patches

- `patches/apply_v030_patch.py` restores the verified v0.3.0 bundle from `patches/v030/source_bundle.part-*`.
- `patches/apply_v030a_patch.py` applies the small-arena spawn-distance, wave-20 boss reward, and Phantom/Slime hostile death/reward correction.
- The bundle checksum and both validators are executed by the GitHub Actions workflow before compiling.


## v0.4.0 user weapon assets

- `topor.bbmodel` / `topor.png` and `vilka.bbmodel` / `vilka.png` are preserved unchanged in `patches/user_assets/` and copied to the restored project's source-model folder.
- Blood Emerald Axe: 11 damage, 0.85 attack speed, third-hit bleed and a 14-second forward cleave.
- Fork: 2.6 damage, 2.40 attack speed; very weak free starter weapon for newly initialized players.
- The shop has 14 offers. Existing weapon IDs, stats and held transforms are not changed.
