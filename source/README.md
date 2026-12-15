# Source archive

The source archive is stored as the unchanged v0.2.2 Forge project plus reproducible v0.2.4 and v0.2.5 pose patches. The archive is split into base64 parts because the GitHub connector cannot directly create a binary archive file.

## Restore on Windows (PowerShell)

From the repository root:

```powershell
./scripts/restore-source.ps1
```

## Restore on Linux / macOS / Git Bash

```bash
bash scripts/restore-source.sh
```

Both scripts restore the v0.2.2 source archive, apply `patches/apply_v024_patch.py` followed by `patches/apply_v025_patch.py`, and run `tools/validate_assets.py`. The resulting `project/` directory is version 0.2.5.

## Source archive integrity

- Base archive version: 0.2.2
- Resulting source version after patches: 0.2.5
- Minecraft: 1.20.1
- Forge: 47.2.0
- Java: 17
- Archive: `Gladiators-Source-v0.2.2.tar.xz`
- SHA-256: `39c2862563c69c40b2fd0758495f5d226c819dcd386eb5ef090c9306ed6812ff`

The v0.2.4 patch first restores the intended per-model baseline from v0.2.2. The v0.2.5 patch then reverses the Dragon Sword and Machete by 180 degrees, lowers and moves them forward, nudges the Sledgehammer right and forward, lowers/moves the Bat forward, enlarges the Spear by 18% around its grip and increases its held scale moderately, and reverses/shifts the Flame Sovereign's Blade left/down/forward. Original Blockbench files and PNG textures are not changed.

- [v0.2.5 patch script](../patches/apply_v025_patch.py)
