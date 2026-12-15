#!/usr/bin/env python3
"""Apply the v0.2.4 per-weapon held-pose correction to the pristine v0.2.2 archive."""
import json
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else None
if root is None or not (root / "gradle.properties").is_file():
    raise SystemExit("Usage: apply_v024_patch.py <project-dir>")

properties = root / "gradle.properties"
text = properties.read_text()
if "mod_version=0.2.4" in text:
    print("v0.2.4 patch already applied")
    raise SystemExit(0)
if "mod_version=0.2.2" not in text:
    raise SystemExit("Expected the pristine v0.2.2 source archive")

models_dir = root / "src/main/resources/assets/gladiators/models/item"
contexts = (
    "thirdperson_righthand",
    "thirdperson_lefthand",
    "firstperson_righthand",
    "firstperson_lefthand",
)

# Load only the two models that need a v0.2.4-specific edit.
# Bat, Machete, Spear and Sledgehammer deliberately remain byte-for-byte
# identical to their v0.2.2 runtime model JSONs. This removes the blanket
# yaw reversal and the extra 25% Spear stretch introduced in v0.2.3.
dragon_path = models_dir / "sword2.json"
dragon = json.loads(dragon_path.read_text())
boss_path = models_dir / "flame_boss_sword.json"
boss = json.loads(boss_path.read_text())

# Seat the Dragon Sword lower in both first- and third-person, while keeping
# the sword's original v0.2.2 model geometry and hand-facing orientation.
for context in contexts[:2]:
    dragon["display"][context]["translation"][1] = 2.05
for context in contexts[2:]:
    dragon["display"][context]["translation"][1] = 2.0

# The Flame Sovereign's Blade was aimed back toward the wielder. Rotate it
# right by 90 degrees in every held context; GUI/ground/fixed poses are intact.
boss_yaw_before = {
    context: boss["display"][context]["rotation"][1]
    for context in contexts
}
for context in contexts:
    boss["display"][context]["rotation"][1] = round(
        boss_yaw_before[context] + 90.0, 4
    )

for path, model in ((dragon_path, dragon), (boss_path, boss)):
    path.write_text(json.dumps(model, ensure_ascii=False, indent=2) + "\n")

properties.write_text(text.replace("mod_version=0.2.2", "mod_version=0.2.4"))

# The base validator already checks the v0.2.2 outward yaw and Spear length.
# Update only its success label to describe the actual, per-weapon patch.
validator = root / "tools/validate_assets.py"
validator_text = validator.read_text()
old_label = (
    "PASS display: larger Bat/Machete, centered grips, extended Spear, "
    "outward yaw, larger F5 boss blade"
)
new_label = (
    "PASS display: restored v0.2.2 poses for Bat/Machete/Spear/Hammer, "
    "lower Dragon Sword, boss blade +90 yaw"
)
if old_label not in validator_text:
    raise SystemExit("Could not find the expected base validator success label")
validator.write_text(validator_text.replace(old_label, new_label))

# Fail early if any of the requested changes did not land exactly.
for context in contexts[:2]:
    assert dragon["display"][context]["translation"][1] == 2.05
for context in contexts[2:]:
    assert dragon["display"][context]["translation"][1] == 2.0
for context in contexts:
    assert boss["display"][context]["rotation"][1] == round(
        boss_yaw_before[context] + 90.0, 4
    )

print("Applied Gladiators v0.2.4 per-weapon held-pose patch")
