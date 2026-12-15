# Source archive

The complete Forge source project is stored as nine base64 text segments because the GitHub connector cannot directly create a binary archive file.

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

The script concatenates `archive.b64.part-aa` through `archive.b64.part-ai`, decodes the base64 stream into an XZ tar archive, and extracts it to `project/`.

## Archive integrity

- Source version: 0.2.1
- Minecraft: 1.20.1
- Forge: 47.2.0
- Java: 17
- Archive: `Gladiators-Source-v0.2.1.tar.xz`

Archive SHA-256: `b522e575ba913dde86a6716016a2a085a435aeba580d13464132fa293c9d5d03`. Do not edit individual segments. Regenerate the full archive and all nine parts together when updating the source package.
