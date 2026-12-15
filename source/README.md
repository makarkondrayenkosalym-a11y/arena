# Source archive

The source archive is stored as the unchanged v0.2.2 Forge project plus a small reproducible v0.2.3 patch. The archive is split into base64 parts because the GitHub connector cannot directly create a binary archive file.

## Restore on Windows (PowerShell)

From the repository root:

```powershell
./scripts/restore-source.ps1
```

## Restore on Linux / macOS / Git Bash

```bash
bash scripts/restore-source.sh
```

Both scripts restore the v0.2.2 source archive, apply `patches/apply_v023_patch.py`, and run `tools/validate_assets.py`. The resulting `project/` directory is version 0.2.3.

## Source archive integrity

- Base archive version: 0.2.2
- Resulting source version after patch: 0.2.3
- Minecraft: 1.20.1
- Forge: 47.2.0
- Java: 17
- Archive: `Gladiators-Source-v0.2.2.tar.xz`
- SHA-256: `39c2862563c69c40b2fd0758495f5d226c819dcd386eb5ef090c9306ed6812ff`

The patch reverses held yaw for the affected non-boss weapons, lowers Bat/Machete/Dragon Sword, enlarges Bat slightly, lengthens Spear a further 25%, updates the validator and sets mod version 0.2.3. Original Blockbench files and PNG textures are not changed.
