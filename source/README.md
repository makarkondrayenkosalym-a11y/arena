# Source archive

The complete Forge source project is stored as seven base64 text segments because the GitHub connector cannot directly create a binary archive file.

## Restore on Windows (PowerShell)

From the repository root:

```powershell
./scripts/restore-source.ps1
```

This creates `project/` containing the complete Gradle project, original Blockbench files, textures, runtime JSON models, Java source, helper tools and internal documentation.

## Restore on Linux / macOS / Git Bash

```bash
bash scripts/restore-source.sh
```

The script concatenates `archive.b64.part-aa` through `archive.b64.part-ag`, decodes the base64 stream into an XZ tar archive, and extracts it to `project/`.

## Archive integrity

- Source version: 0.2.0
- Minecraft: 1.20.1
- Forge: 47.2.0
- Java: 17
- Archive: `Gladiators-Source-v0.2.0.tar.xz`

Keep the parts in the repository. Do not edit an individual base64 segment. To update the project archive, regenerate the complete tar.xz and all segments together, then update the part files and handoff docs in one coherent change.
