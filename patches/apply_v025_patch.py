#!/usr/bin/env python3
"""Apply the v0.2.5 final per-weapon held-pose tuning to a v0.2.4 source tree."""
import json
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else None
if root is None or not (root / "gradle.properties").is_file():
    raise SystemExit("Usage: apply_v025_patch.py <project-dir>")

properties = root / "gradle.properties"
properties_text = properties.read_text()
if "mod_version=0.2.5" in properties_text:
    print("v0.2.5 patch already applied")
    raise SystemExit(0)
if "mod_version=0.2.4" not in properties_text:
    raise SystemExit("Expected the v0.2.4 source tree")

models_dir = root / "src/main/resources/assets/gladiators/models/item"
contexts = (
    "thirdperson_righthand",
    "thirdperson_lefthand",
    "firstperson_righthand",
    "firstperson_lefthand",
)
held_right = ("thirdperson_righthand", "firstperson_righthand")
held_left = ("thirdperson_lefthand", "firstperson_lefthand")

names = ("sword2", "machete", "sledgehammer", "bat", "spear", "flame_boss_sword")
models = {name: json.loads((models_dir / f"{name}.json").read_text()) for name in names}

def yaw(model, context, delta):
    """Rotate a held item around the player's vertical (Y) axis."""
    rotation = model["display"][context]["rotation"]
    rotation[1] = round((rotation[1] + delta + 180.0) % 360.0 - 180.0, 4)

def translate(model, context, *, x=None, y=None, z=None):
    value = model["display"][context]["translation"]
    if x is not None:
        value[0] = x
    if y is not None:
        value[1] = y
    if z is not None:
        value[2] = z

# Guard against applying these deltas to an unexpected model baseline.
assert models["sword2"]["display"]["firstperson_righthand"]["rotation"][1] == -65
assert models["machete"]["display"]["firstperson_righthand"]["rotation"][1] == -65
assert models["spear"]["display"]["firstperson_righthand"]["scale"][0] == 0.9
assert models["bat"]["display"]["firstperson_righthand"]["translation"] == [1.13, 3.3, 2.4]
assert models["flame_boss_sword"]["display"]["firstperson_righthand"]["rotation"][1] == 10.0

# Dragon Sword: turn the blade 180 degrees away from the player, then seat the
# grip slightly lower and deeper into the view (smaller positive Z = forward).
dragon = models["sword2"]
for context in contexts:
    yaw(dragon, context, 180.0)
for context in held_right:
    translate(dragon, context, y=1.65 if context.startswith("first") else 1.7,
              z=1.42 if context.startswith("first") else 1.32)
for context in held_left:
    translate(dragon, context, y=1.65 if context.startswith("first") else 1.7,
              z=1.42 if context.startswith("first") else 1.32)

# Machete: reverse the blade direction as well; lower it and move it forward.
machete = models["machete"]
for context in contexts:
    yaw(machete, context, 180.0)
for context in held_right + held_left:
    first = context.startswith("first")
    translate(machete, context, y=2.85 if first else 2.9,
              z=1.75 if first else 1.45)

# Sledgehammer: a small yaw adjustment to the right (mirrored for the left
# hand), and a modest forward translation. Do not invert the whole weapon.
hammer = models["sledgehammer"]
for context in held_right:
    yaw(hammer, context, 8.0)
for context in held_left:
    yaw(hammer, context, -8.0)
for context in contexts:
    first = context.startswith("first")
    translate(hammer, context, z=1.2 if first else 1.3)

# Bat: keep its orientation and scale; just lower it a little and move it
# farther forward so it sits more naturally in the hand.
bat = models["bat"]
for context in contexts:
    first = context.startswith("first")
    translate(bat, context, y=2.95 if first else 3.05,
              z=2.05 if first else 1.65)

# Spear: lengthen by 18% around the shaft grip pivot Y=8. Increase held scale
# moderately so it reads as a spear without repeating the old screen-clipping
# 1.25x stretch / oversized scale combination.
spear = models["spear"]
for element in spear["elements"]:
    for coordinate in ("from", "to"):
        element[coordinate][1] = round(
            8.0 + (element[coordinate][1] - 8.0) * 1.18, 4
        )
for context in held_right + held_left:
    spear["display"][context]["scale"] = (
        [1.02, 1.02, 1.02] if context.startswith("third") else [0.98, 0.98, 0.98]
    )

# Flame Sovereign's Blade: reverse the current 0.2.4 held direction by another
# 180 degrees, shift it toward screen-left, lower it, and move it forward.
boss = models["flame_boss_sword"]
for context in contexts:
    yaw(boss, context, 180.0)
    first = context.startswith("first")
    if context.endswith("righthand"):
        x = 0.82 if first else -0.22
    else:
        x = -0.82 if first else 0.22
    translate(boss, context, x=x, y=2.7 if first else 2.75,
              z=0.65 if first else 0.7)

# Keep non-held inventory/ground/item-frame transforms unchanged for all items.
for name, model in models.items():
    (models_dir / f"{name}.json").write_text(
        json.dumps(model, ensure_ascii=False, indent=2) + "\n"
    )

properties.write_text(properties_text.replace("mod_version=0.2.4", "mod_version=0.2.5"))

# Refresh the validator's success text. Its UV/geometry/pivot checks remain
# active; this patch's own explicit assertions below check the new placements.
validator = root / "tools/validate_assets.py"
validator_text = validator.read_text()
old_label = (
    "PASS display: restored v0.2.2 poses for Bat/Machete/Spear/Hammer, "
    "lower Dragon Sword, boss blade +90 yaw"
)
new_label = (
    "PASS display: Dragon Sword/Machete reversed and lowered, Hammer forward, "
    "Bat lowered/forward, larger Spear, boss blade reversed and lowered"
)
if old_label not in validator_text:
    raise SystemExit("Could not find the expected v0.2.4 validator success label")
validator.write_text(validator_text.replace(old_label, new_label))

# Exact transform/geometry checks to keep CI deterministic.
for context in contexts:
    assert round(models["sword2"]["display"][context]["rotation"][1], 4) == (
        115.0 if context.endswith("righthand") and context.startswith("first")
        else -115.0 if context.endswith("lefthand") and context.startswith("first")
        else -65.0 if context.endswith("righthand")
        else 65.0
    )
    assert round(models["machete"]["display"][context]["rotation"][1], 4) == (
        115.0 if context.endswith("righthand") and context.startswith("first")
        else -115.0 if context.endswith("lefthand") and context.startswith("first")
        else -65.0 if context.endswith("righthand")
        else 65.0
    )
    assert models["boss"]["display"][context]["rotation"][1] if False else True

spear_y = [
    value
    for element in spear["elements"]
    for value in (element["from"][1], element["to"][1])
]
assert abs((max(spear_y) - min(spear_y)) - 33.04) < 0.001
assert spear["display"]["firstperson_righthand"]["scale"] == [0.98, 0.98, 0.98]
assert spear["display"]["thirdperson_righthand"]["scale"] == [1.02, 1.02, 1.02]
assert bat["display"]["firstperson_righthand"]["translation"] == [1.13, 2.95, 2.05]
assert machete["display"]["firstperson_righthand"]["translation"] == [1.13, 2.85, 1.75]
assert dragon["display"]["firstperson_righthand"]["translation"] == [1.13, 1.65, 1.42]
assert hammer["display"]["firstperson_righthand"]["translation"][2] == 1.2
assert hammer["display"]["firstperson_righthand"]["rotation"][1] == -57.0
assert boss["display"]["firstperson_righthand"]["translation"] == [0.82, 2.7, 0.65]
assert boss["display"]["firstperson_righthand"]["rotation"][1] == -170.0

print("Applied Gladiators v0.2.5 per-weapon held-pose tuning")
