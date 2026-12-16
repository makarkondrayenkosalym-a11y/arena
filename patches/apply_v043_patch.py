#!/usr/bin/env python3
"""Gladiators v0.4.3: restore the combat axe tab and v0.4.0 held poses."""
import json
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()

# 1) Restore the Blood Emerald Axe to the Combat creative tab.
mod_items = root / "src/main/java/com/makarkondrayenkosalym/gladiators/registry/ModItems.java"
if not mod_items.is_file():
    raise SystemExit("Missing registry/ModItems.java")
source = mod_items.read_text(encoding="utf-8")
method_start = source.find("public static void addCombatTabItems")
if method_start < 0:
    raise SystemExit("Cannot find addCombatTabItems method")
method_open = source.find("{", method_start)
depth = 0
method_close = -1
for i in range(method_open, len(source)):
    if source[i] == "{":
        depth += 1
    elif source[i] == "}":
        depth -= 1
        if depth == 0:
            method_close = i
            break
if method_close < 0:
    raise SystemExit("Cannot locate end of addCombatTabItems")
method = source[method_start:method_close + 1]

def get_tab_block(text, tab):
    match = re.search(
        r"if\s*\(\s*event\.getTabKey\(\)\s*==\s*CreativeModeTabs\."
        + re.escape(tab) + r"\s*\)\s*\{",
        text,
    )
    if not match:
        raise SystemExit("Missing CreativeModeTabs." + tab + " block")
    opening = text.find("{", match.start())
    level = 0
    for pos in range(opening, len(text)):
        if text[pos] == "{":
            level += 1
        elif text[pos] == "}":
            level -= 1
            if level == 0:
                return match.start(), opening, pos
    raise SystemExit("Unclosed CreativeModeTabs." + tab + " block")

combat = get_tab_block(method, "COMBAT")
ingredients = get_tab_block(method, "INGREDIENTS")
accept_re = re.compile(r"event\.accept\(\s*BLOOD_EMERALD_AXE\.get\(\)\s*\)\s*;")
accepts = list(accept_re.finditer(method))
if len(accepts) != 1:
    raise SystemExit(f"Expected exactly one Blood Emerald Axe creative-tab entry, found {len(accepts)}")
item_entry = accepts[0]
if ingredients[1] < item_entry.start() < ingredients[2]:
    method = method[:item_entry.start()] + method[item_entry.end():]
    combat = get_tab_block(method, "COMBAT")
    indent_match = re.search(r"\n([ \t]*)event\.accept\(", method[combat[1]:combat[2]])
    indent = indent_match.group(1) if indent_match else "            "
    method = method[:combat[2]] + "\n" + indent + "event.accept(BLOOD_EMERALD_AXE.get());\n        " + method[combat[2]:]
elif not (combat[1] < item_entry.start() < combat[2]):
    raise SystemExit("Blood Emerald Axe entry is not inside the Combat or Ingredients tab block")

source = source[:method_start] + method + source[method_close + 1:]
mod_items.write_text(source, encoding="utf-8")

# 2) Restore the weapon display transforms from the v0.4.0 layout.
models = root / "src/main/resources/assets/gladiators/models/item"

def read_model(name):
    path = models / (name + ".json")
    if not path.is_file():
        raise SystemExit("Missing item model: " + str(path))
    data = json.loads(path.read_text(encoding="utf-8"))
    if "display" not in data:
        raise SystemExit("Missing display transforms in " + name + ".json")
    return path, data

def set_held_pose(name, first_y, third_y, first_scale=None, third_scale=None):
    path, data = read_model(name)
    display = data["display"]
    for hand in ("firstperson_righthand", "firstperson_lefthand"):
        if hand not in display or len(display[hand].get("translation", [])) != 3:
            raise SystemExit(f"Missing/invalid {name} display.{hand}")
        display[hand]["translation"][1] = first_y
        if first_scale is not None:
            display[hand]["scale"] = [first_scale] * 3
    for hand in ("thirdperson_righthand", "thirdperson_lefthand"):
        if hand not in display or len(display[hand].get("translation", [])) != 3:
            raise SystemExit(f"Missing/invalid {name} display.{hand}")
        display[hand]["translation"][1] = third_y
        if third_scale is not None:
            display[hand]["scale"] = [third_scale] * 3
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return display

fork = set_held_pose("fork", 2.35, 2.60)
axe = set_held_pose("blood_emerald_axe", 2.55, 2.85, 0.92, 0.98)

# 3) Bump the mod version.
properties = root / "gradle.properties"
if not properties.is_file():
    raise SystemExit("Missing gradle.properties")
props = properties.read_text(encoding="utf-8")
updated, count = re.subn(r"(?m)^mod_version=.*$", "mod_version=0.4.3", props)
if count != 1:
    raise SystemExit(f"Expected one mod_version setting, found {count}")
properties.write_text(updated, encoding="utf-8")

# 4) Update the arena validator's version and creative-tab expectation.
validator = root / "tools/validate_arena_features.py"
if not validator.is_file():
    raise SystemExit("Missing tools/validate_arena_features.py")
checks = validator.read_text(encoding="utf-8")
checks, version_count = re.subn(r"mod_version=0\.4\.2", "mod_version=0.4.3", checks, count=1)
if version_count != 1:
    raise SystemExit(f"Expected validator to contain mod_version=0.4.2 once, found {version_count}")
old_combat = 'assert "BLOOD_EMERALD_AXE.get()" not in combat_tab'
old_items = 'assert "BLOOD_EMERALD_AXE.get()" in items_tab'
if old_combat not in checks or old_items not in checks:
    raise SystemExit("Could not locate v0.4.2 creative-tab regression assertions")
checks = checks.replace(old_combat, 'assert "BLOOD_EMERALD_AXE.get()" in combat_tab', 1)
checks = checks.replace(old_items, 'assert "BLOOD_EMERALD_AXE.get()" not in items_tab', 1)
if "v0.4.3 combat axe and held-pose regression checks" not in checks:
    checks += """
\n# v0.4.3 combat axe and held-pose regression checks
assert "BLOOD_EMERALD_AXE.get()" in combat_tab
assert "BLOOD_EMERALD_AXE.get()" not in items_tab
"""
validator.write_text(checks, encoding="utf-8")

# Fail fast if the requested transforms were not written exactly.
for hand in ("firstperson_righthand", "firstperson_lefthand"):
    assert fork[hand]["translation"][1] == 2.35
    assert axe[hand]["translation"][1] == 2.55
    assert axe[hand]["scale"] == [0.92, 0.92, 0.92]
for hand in ("thirdperson_righthand", "thirdperson_lefthand"):
    assert fork[hand]["translation"][1] == 2.60
    assert axe[hand]["translation"][1] == 2.85
    assert axe[hand]["scale"] == [0.98, 0.98, 0.98]

print("Applied Gladiators v0.4.3: Blood Emerald Axe restored to Combat; v0.4.0 held poses restored for fork and axe.")
