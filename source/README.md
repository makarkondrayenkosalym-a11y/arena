# Source archive

The source archive is stored as the unchanged v0.2.2 Forge project plus reproducible v0.2.4, v0.2.5 and v0.2.6 pose patches. The archive is split into base64 parts because the GitHub connector cannot directly create a binary archive file.

## Restore on Windows (PowerShell)

From the repository root:

```powershell
./scripts/restore-source.ps1
```

## Restore on Linux / macOS / Git Bash

```bash
bash scripts/restore-source.sh
```

Both scripts restore the v0.2.2 source archive, apply `patches/apply_v024_patch.py`, `patches/apply_v025_patch.py` and `patches/apply_v026_patch.py` in order, and run `tools/validate_assets.py`. The resulting `project/` directory is version 0.2.6.

## Source archive integrity

- Base archive version: 0.2.2
- Resulting source version after patches: 0.2.6
- Minecraft: 1.20.1
- Forge: 47.2.0
- Java: 17
- Archive: `Gladiators-Source-v0.2.2.tar.xz`
- SHA-256: `39c2862563c69c40b2fd0758495f5d226c819dcd386eb5ef090c9306ed6812ff`

The v0.2.4 patch establishes the first held-pose baseline; v0.2.5 applies per-weapon positions and facing. The v0.2.6 patch straightens the Machete, Dragon Sword and Flame Sovereign's Blade by removing sideways Z roll and adding a small forward X pitch. It centres the Machete away from the screen edge and lowers the Dragon Sword slightly in the hand. Sledgehammer, Bat and Spear are left unchanged from v0.2.5. Original Blockbench files and PNG textures are not changed.

- [v0.2.5 patch script](../patches/apply_v025_patch.py)

- [v0.2.6 straight-blade patch](../patches/apply_v026_patch.py)
