# Source archive

The complete Forge source project is stored as 13 base64 text segments because the GitHub connector cannot directly create a binary archive file.

## Restore on Windows (PowerShell)

From the repository root:

```powershell
./scripts/restore-source.ps1
```

This creates `project/` containing the complete Gradle project, original Blockbench files, textures, runtime JSON models, Java source, helper tools and internal documentation. The PowerShell script checks the number of segments and verifies the archive SHA-256 before extraction.

## Restore on Linux / macOS / Git Bash

```bash
bash scripts/restore-source.sh
```

The segments are concatenated in normal filename order: `archive.b64.part-aa`, `archive.b64.part-ab`, `archive.b64.part-ab1` through `archive.b64.part-ab5`, then `archive.b64.part-ac` through `archive.b64.part-ah`.

## Archive integrity

- Source version: 0.2.2
- Minecraft: 1.20.1
- Forge: 47.2.0
- Java: 17
- Archive: `Gladiators-Source-v0.2.2.tar.xz`
- SHA-256: `39c2862563c69c40b2fd0758495f5d226c819dcd386eb5ef090c9306ed6812ff`

Do not edit an individual base64 segment. Regenerate the full archive and all 13 segments together when updating the source package.
