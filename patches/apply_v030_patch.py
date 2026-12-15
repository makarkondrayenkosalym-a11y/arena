#!/usr/bin/env python3
"""Apply the v0.3.0 arena/waves/shop source bundle to the restored v0.2.6 project."""
from __future__ import annotations

import hashlib
import io
import sys
import tarfile
from pathlib import Path

EXPECTED_BUNDLE_SHA256 = "b21f9c6a7e8de2708db4dd6942dbd64a84165d9de6b4832241bd1b1e7a68d223"
PARTS = (
    "01",
    "02",
    "03",
    "03b",
    "04",
    "05",
)

root = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else None
if root is None or not (root / "gradle.properties").is_file():
    raise SystemExit("Usage: apply_v030_patch.py <project-dir>")

properties = root / "gradle.properties"
properties_text = properties.read_text(encoding="utf-8")
if "mod_version=0.2.6" not in properties_text and "mod_version=0.3.0" not in properties_text:
    raise SystemExit("Expected the restored v0.2.6 project")

bundle_dir = Path(__file__).resolve().parent / "v030"
encoded = "".join(
    (bundle_dir / f"source_bundle.part-{part}").read_text(encoding="ascii").strip()
    for part in PARTS
)
try:
    compressed = __import__("base64").b64decode(encoded, validate=True)
except Exception as exc:
    raise SystemExit(f"Invalid v0.3.0 source bundle base64: {exc}") from exc

actual_hash = hashlib.sha256(compressed).hexdigest()
if actual_hash != EXPECTED_BUNDLE_SHA256:
    raise SystemExit(
        "v0.3.0 source bundle checksum mismatch: "
        f"expected {EXPECTED_BUNDLE_SHA256}, got {actual_hash}"
    )

written = []
with tarfile.open(fileobj=io.BytesIO(compressed), mode="r:xz") as archive:
    for member in archive.getmembers():
        if not member.isfile():
            raise SystemExit(f"Unexpected non-file archive member: {member.name}")
        target = (root / member.name).resolve()
        if root not in target.parents and target != root:
            raise SystemExit(f"Unsafe archive path: {member.name}")
        source = archive.extractfile(member)
        if source is None:
            raise SystemExit(f"Could not read archive member: {member.name}")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source.read())
        written.append(member.name)

if len(written) != 17:
    raise SystemExit(f"Unexpected v0.3.0 bundle file count: {len(written)}")

final_properties = properties.read_text(encoding="utf-8")
if "mod_version=0.3.0" not in final_properties:
    raise SystemExit("The v0.3.0 source bundle did not set mod_version=0.3.0")

required = (
    "src/main/java/com/makarkondrayenkosalym/gladiators/arena/ArenaWaveManager.java",
    "src/main/java/com/makarkondrayenkosalym/gladiators/arena/ArenaSavedData.java",
    "src/main/java/com/makarkondrayenkosalym/gladiators/menu/ShopMenu.java",
    "src/main/java/com/makarkondrayenkosalym/gladiators/item/ArenaAxeItem.java",
    "tools/validate_arena_features.py",
)
for relative in required:
    if not (root / relative).is_file():
        raise SystemExit(f"Missing v0.3.0 source file after extraction: {relative}")

print(
    "Applied Gladiators v0.3.0 source bundle "
    f"({len(written)} files; SHA-256 {actual_hash})"
)
