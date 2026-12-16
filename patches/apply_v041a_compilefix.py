#!/usr/bin/env python3
"""Compile compatibility fixes for Gladiators v0.4.1 on Forge 1.20.1."""
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
base = root / "src/main/java/com/makarkondrayenkosalym/gladiators"


def replace_once(path: Path, old: str, new: str) -> None:
    source = path.read_text(encoding="utf-8")
    if new in source:
        return
    if old not in source:
        raise SystemExit(f"Compile-fix marker missing in {path.name}: {old[:100]!r}")
    path.write_text(source.replace(old, new, 1), encoding="utf-8")


replace_once(
    base / "arena/ArenaSavedData.java",
    "data.mobSpawnPoints.add(BlockPos.of(spawnPoints.getLong(i)));",
    "data.mobSpawnPoints.add(BlockPos.of(((LongTag) spawnPoints.get(i)).getAsLong()));",
)
replace_once(
    base / "arena/ArenaEvents.java",
    """        ServerLevel arenaLevel = player.getServer().getAllLevels().stream()
                .filter(candidate -> candidate.dimension().location().toString().equals(data.getDimension()))
                .findFirst().orElse(null);""",
    """        ServerLevel arenaLevel = null;
        for (ServerLevel candidate : player.getServer().getAllLevels()) {
            if (candidate.dimension().location().toString().equals(data.getDimension())) {
                arenaLevel = candidate;
                break;
            }
        }""",
)
print("Applied Gladiators v0.4.1 Forge 1.20.1 compile fixes")
