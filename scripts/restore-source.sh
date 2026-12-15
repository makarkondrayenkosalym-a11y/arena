#!/usr/bin/env bash
set -euo pipefail

mkdir -p project
cat source/archive.b64.part-* | base64 --decode > /tmp/Gladiators-Source-v0.2.1.tar.xz
tar -xJf /tmp/Gladiators-Source-v0.2.1.tar.xz -C project

echo "Gladiators source restored to: ./project/"
