#!/usr/bin/env python3
"""Apply v0.2.6 upright/forward held poses to the v0.2.5 source tree."""
import json
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else None
if root is None or not (root / "gradle.properties").is_file():
    raise SystemExit("Usage: apply_v026_patch.py <project-dir>")

properties = root / "gradle.properties"
properties_text = properties.read_text()
if "mod_version=0.2.6" in properties_text:
    print("v0.2.6 patch already applied")
    raise SystemExit(0)
if "mod_version=0.2.5" not in properties_text:
    raise SystemExit("Expected the v0.2.5 source tree")

models_dir = root / "src/main/resources/assets/gladiators/models/item"
contexts = (
    "firstperson_righthand",
    "firstperson_lefthand",
    "thirdperson_righthand",
    "thirdperson_lefthand",
)
first_person = contexts[:2]
third_person = contexts[2:]

names = ("machete", "sword2", "flame_boss_sword")
models = {
    name: json.loads((models_dir / f"{name}.json").read_text())
    for name in names
}

# These asserts protect the patch from being applied to the wrong baseline.
assert models["machete"]["display"]["firstperson_righthand"]["rotation"] == [0, 115.0, -18]
assert models["sword2"]["display"]["firstperson_righthand"]["rotation"] == [0, 115.0, 25]
assert models["flame_boss_sword"]["display"]["firstperson_righthand"]["rotation"] == [0, -170.0, 25]

# Key fix: the swords were leaning sideways because of their non-zero Z roll.
# Remove that roll entirely, keep each model's already-established Y facing,
# and give all three only a small forward X pitch so the blades remain upright.
for name in names:
    model = models[name]
    for context in contexts:
        rotation = model["display"][context]["rotation"]
        rotation[0] = -12.0
        rotation[1] = 0.0
        rotation[2] = 0.0

# Machete: the previous first-person X offset pushed it to the far right.
# Centre it toward the reticle, lower it, and bring it slightly forward.
machete = models["machete"]
machete["display"]["firstperson_righthand"]["translation"] = [0.35, 2.55, 1.35]
machete["display"]["firstperson_lefthand"]["translation"] = [-0.35, 2.55, 1.35]
machete["display"]["thirdperson_righthand"]["translation"] = [0.0, 2.65, 1.25]
machete["display"]["thirdperson_lefthand"]["translation"] = [0.0, 2.65, 1.25]

# Chinese Dragon Sword: seat the grip a little lower in the hand and centre it.
dragon = models["sword2"]
dragon["display"]["firstperson_righthand"]["translation"] = [0.85, 1.35, 1.2]
dragon["display"]["firstperson_lefthand"]["translation"] = [-0.85, 1.35, 1.2]
dragon["display"]["thirdperson_righthand"]["translation"] = [0.0, 1.45, 1.15]
dragon["display"]["thirdperson_lefthand"]["translation"] = [0.0, 1.45, 1.15]

# Flame Sovereign's Blade: preserve its current facing around Y and position
# generally, but make its blade stand straight and point slightly forward.
boss = models["flame_boss_sword"]
boss["display"]["firstperson_righthand"]["translation"] = [0.72, 2.45, 0.45]
boss["display"]["firstperson_lefthand"]["translation"] = [-0.72, 2.45, 0.45]
boss["display"]["thirdperson_righthand"]["translation"] = [-0.10, 2.55, 0.50]
boss["display"]["thirdperson_lefthand"]["translation"] = [0.10, 2.55, 0.50]

for name, model in models.items():
    (models_dir / f"{name}.json").write_text(
        json.dumps(model, ensure_ascii=False, indent=2) + "\n"
    )

properties.write_text(properties_text.replace("mod_version=0.2.5", "mod_version=0.2.6"))

# Extend the existing asset validator with direct checks for the held poses.
validator = root / "tools/validate_assets.py"
validator_text = validator.read_text()
old_label = (
    "PASS display: Dragon Sword/Machete reversed and lowered, Hammer forward, "
    "Bat lowered/forward, larger Spear, boss blade reversed and lowered"
)
new_label = (
    "PASS display: Machete centred/upright, Dragon Sword lower/upright, "
    "boss blade upright/forward; hammer untouched"
)
if old_label not in validator_text:
    raise SystemExit("Could not find the expected v0.2.5 validator success label")

checks = '''
    # v0.2.6 held blades: no sideways roll, slight forward pitch.
    for item_name, item_model in (("machete", machete), ("sword2", dragon_sword), ("flame_boss_sword", boss_blade)):
        for held_context in ("firstperson_righthand", "firstperson_lefthand", "thirdperson_righthand", "thirdperson_lefthand"):
            held_rotation = item_model["display"][held_context]["rotation"]
            assert held_rotation[0] == -12.0, f"{item_name} must pitch slightly forward"
            assert held_rotation[1] == 0.0, f"{item_name} must face directly forward"
            assert held_rotation[2] == 0.0, f"{item_name} must not lean sideways"

    assert machete["display"]["firstperson_righthand"]["translation"] == [0.35, 2.55, 1.35]
    assert machete["display"]["firstperson_lefthand"]["translation"] == [-0.35, 2.55, 1.35]
    assert dragon_sword["display"]["firstperson_righthand"]["translation"] == [0.85, 1.35, 1.2]
    assert dragon_sword["display"]["firstperson_lefthand"]["translation"] == [-0.85, 1.35, 1.2]
    assert boss_blade["display"]["firstperson_righthand"]["translation"] == [0.72, 2.45, 0.45]
    assert boss_blade["display"]["firstperson_lefthand"]["translation"] == [-0.72, 2.45, 0.45]
'''
label_position = validator_text.rfind(old_label)
if label_position < 0:
    raise SystemExit("Could not locate the v0.2.5 validator success label")
print_position = validator_text.rfind("print(", 0, label_position)
if print_position < 0:
    raise SystemExit("Could not locate validator success print statement")
validator_text = (
    validator_text[:print_position]
    + checks
    + "\n"
    + validator_text[print_position:]
)
validator_text = validator_text.replace(old_label, new_label)
if checks.strip() not in validator_text:
    raise SystemExit("Failed to add v0.2.6 held-pose validator assertions")
validator.write_text(validator_text)

print("Applied Gladiators v0.2.6 upright/forward held-pose correction")
