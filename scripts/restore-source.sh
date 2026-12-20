#!/usr/bin/env bash
set -euo pipefail

mkdir -p project
cat source/archive.b64.part-* | base64 --decode > /tmp/Gladiators-Source-v0.2.2.tar.xz
echo "39c2862563c69c40b2fd0758495f5d226c819dcd386eb5ef090c9306ed6812ff  /tmp/Gladiators-Source-v0.2.2.tar.xz" | sha256sum --check
tar -xJf /tmp/Gladiators-Source-v0.2.2.tar.xz -C project
python3 patches/apply_v024_patch.py project
python3 patches/apply_v025_patch.py project
python3 patches/apply_v026_patch.py project
python3 patches/apply_v030_patch.py project
python3 patches/apply_v030a_patch.py project
python3 patches/apply_v040_patch.py project .
python3 patches/apply_v041_patch.py project
python3 patches/apply_v041a_compilefix.py project
python3 patches/apply_v042_patch.py project
python3 patches/apply_v042b_validator_fix.py project
python3 patches/apply_v043_patch.py project
python3 patches/apply_v044_patch.py project
python3 patches/apply_v045_patch.py project
python3 patches/apply_v046_patch.py project
python3 patches/apply_v047_patch.py project
python3 project/tools/validate_assets.py
python3 project/tools/validate_arena_features.py

echo "Gladiators v0.4.7 source restored to: ./project/"
