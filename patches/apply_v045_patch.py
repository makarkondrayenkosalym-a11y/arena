#!/usr/bin/env python3
"""Gladiators v0.4.5: seat the Fork and Blood Emerald Axe in the hand."""
import json
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
model_dir = root / "src/main/resources/assets/gladiators/models/item"

# Values are taken from the previously built v0.4.1 JAR, which had the
# lower, hand-seated poses. Only held display contexts are changed.
POSES = {
    "fork": {
        "firstperson_righthand": (1.55, 1.04),
        "firstperson_lefthand": (-1.13, 1.04),
        "thirdperson_righthand": (1.90, 1.02),
        "thirdperson_lefthand": (1.90, 1.02),
    },
    "blood_emerald_axe": {
        "firstperson_righthand": (1.80, 1.02),
        "firstperson_lefthand": (1.80, 1.02),
        "thirdperson_righthand": (2.10, 1.06),
        "thirdperson_lefthand": (2.10, 1.06),
    },
}

# The fork's left/right first-person X offsets must remain mirrored.
for item_name, hands in POSES.items():
    path = model_dir / (item_name + ".json")
    if not path.is_file():
        raise SystemExit("Missing item model: " + str(path))
    model = json.loads(path.read_text(encoding="utf-8"))
    display = model.get("display")
    if not isinstance(display, dict):
        raise SystemExit("Missing display section in " + item_name + ".json")

    for context, (target_y, target_scale) in hands.items():
        transform = display.get(context)
        if not isinstance(transform, dict):
            raise SystemExit(f"Missing {item_name}.display.{context}")
        translation = transform.get("translation")
        if not isinstance(translation, list) or len(translation) != 3:
            raise SystemExit(f"Invalid translation in {item_name}.display.{context}")
        scale = transform.get("scale")
        if not isinstance(scale, list) or len(scale) != 3:
            raise SystemExit(f"Invalid scale in {item_name}.display.{context}")

        # Preserve X/Z offsets and all rotations. Lower only the item grip
        # and restore the known hand scale from v0.4.1.
        translation[1] = target_y
        transform["scale"] = [target_scale, target_scale, target_scale]

    path.write_text(json.dumps(model, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# Check left/right hand poses and exact coordinates after serialization.
for item_name, hands in POSES.items():
    model = json.loads((model_dir / (item_name + ".json")).read_text(encoding="utf-8"))
    for context, (target_y, target_scale) in hands.items():
        transform = model["display"][context]
        assert transform["translation"][1] == target_y
        assert transform["scale"] == [target_scale] * 3

fork = json.loads((model_dir / "fork.json").read_text(encoding="utf-8"))
axe = json.loads((model_dir / "blood_emerald_axe.json").read_text(encoding="utf-8"))
assert fork["display"]["firstperson_righthand"]["translation"][1] == 1.55
assert fork["display"]["thirdperson_righthand"]["translation"][1] == 1.90
assert axe["display"]["firstperson_righthand"]["translation"][1] == 1.80
assert axe["display"]["thirdperson_righthand"]["translation"][1] == 2.10

# Bump the mod version.
properties = root / "gradle.properties"
props = properties.read_text(encoding="utf-8")
updated, count = re.subn(r"(?m)^mod_version=0\.4\.4$", "mod_version=0.4.5", props)
if count != 1:
    raise SystemExit(f"Expected one mod_version=0.4.4 setting, found {count}")
properties.write_text(updated, encoding="utf-8")

# Keep the arena validator aligned with the new release and add pose assertions.
validator = root / "tools/validate_arena_features.py"
checks = validator.read_text(encoding="utf-8")
checks, count = re.subn(r"mod_version=0\.4\.4", "mod_version=0.4.5", checks, count=1)
if count != 1:
    raise SystemExit("Could not bump arena validator version to 0.4.5")
if "v0.4.5 held pose regression checks" not in checks:
    checks += """
# v0.4.5 held pose regression checks
import json as _json
_fork_pose = _json.loads((ROOT / "src/main/resources/assets/gladiators/models/item/fork.json").read_text(encoding="utf-8"))["display"]
_axe_pose = _json.loads((ROOT / "src/main/resources/assets/gladiators/models/item/blood_emerald_axe.json").read_text(encoding="utf-8"))["display"]
assert _fork_pose["firstperson_righthand"]["translation"][1] == 1.55
assert _fork_pose["firstperson_lefthand"]["translation"][1] == 1.55
assert _fork_pose["thirdperson_righthand"]["translation"][1] == 1.90
assert _fork_pose["thirdperson_lefthand"]["translation"][1] == 1.90
assert _axe_pose["firstperson_righthand"]["translation"][1] == 1.80
assert _axe_pose["firstperson_lefthand"]["translation"][1] == 1.80
assert _axe_pose["thirdperson_righthand"]["translation"][1] == 2.10
assert _axe_pose["thirdperson_lefthand"]["translation"][1] == 2.10
"""
validator.write_text(checks, encoding="utf-8")

print("Applied Gladiators v0.4.5: Fork held Y=1.55/1.90, Blood Emerald Axe held Y=1.80/2.10; held scales restored from built v0.4.1.")
