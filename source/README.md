# Source archive

The source archive is stored as the unchanged v0.2.2 Forge project plus a small reproducible v0.2.4 patch. The archive is split into base64 parts because the GitHub connector cannot directly create a binary archive file.

## Restore on Windows (PowerShell)

From the repository root:

```powershell
./scripts/restore-source.ps1
```

## Restore on Linux / macOS / Git Bash

```bash
bash scripts/restore-source.sh
```

Both scripts restore the v0.2.2 source archive, apply `patches/apply_v024_patch.py`, and run `tools/validate_assets.py`. The resulting `project/` directory is version 0.2.4.

## Source archive integrity

- Base archive version: 0.2.2
- Resulting source version after patch: 0.2.4
- Minecraft: 1.20.1
- Forge: 47.2.0
- Java: 17
- Archive: `Gladiators-Source-v0.2.2.tar.xz`
- SHA-256: `39c2862563c69c40b2fd0758495f5d226c819dcd386eb5ef090c9306ed6812ff`

The patch restores the v0.2.2 held poses for Bat, Machete, Spear and Sledgehammer; lowers the Dragon Sword further; turns Flame Sovereign's Blade right by 90 degrees; updates the validator and sets mod version 0.2.4. The extra 25% Spear stretch and Bat enlargement from v0.2.3 are not applied. Original Blockbench files and PNG textures are not changed.
