#!/usr/bin/env python3
"""Finalize v0.4.2 source validator updates after the main arena patch."""
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
validator = root / "tools" / "validate_arena_features.py"
if not validator.is_file():
    raise SystemExit("Missing tools/validate_arena_features.py")

source = validator.read_text(encoding="utf-8").replace("mod_version=0.4.1", "mod_version=0.4.2")
marker = "# v0.4.2 arena lifecycle and creative-tab regression checks"
if marker not in source:
    source += """
# v0.4.2 arena lifecycle and creative-tab regression checks
require(JAVA / "registry/ModItems.java", ["CreativeModeTabs.INGREDIENTS"])
require(JAVA / "arena/ArenaSavedData.java", ["playerSpawnPosition", "retryCurrentWave", "removeMobSpawnPoint"])
require(JAVA / "arena/ArenaWaveManager.java", ["TEAM_WIPE_TICKS", "PLAYER_INVENTORY_TAG", "findPlayerReturnPosition", "allOnlineParticipantsEliminated", "reviveSpectatorParticipants(commandLevel.getServer(), arenaLevel, data)"])
require(JAVA / "arena/ArenaEvents.java", ["onArenaPlayerDeath", "onArenaPlayerLogin", "suppressEliminatedPlayerDrops", "restorePlayerStateOutsideArena"])
require(JAVA / "arena/ArenaCommands.java", ["setplayer", "removespawn"])
require(JAVA / "menu/ShopMenu.java", ["arena.isWaveActive()", "Во время волны магазин закрыт"])
mod_items = (JAVA / "registry/ModItems.java").read_text(encoding="utf-8")
combat_tab = mod_items.split("CreativeModeTabs.COMBAT", 1)[1].split("CreativeModeTabs.INGREDIENTS", 1)[0]
items_tab = mod_items.split("CreativeModeTabs.INGREDIENTS", 1)[1].split("CreativeModeTabs.TOOLS_AND_UTILITIES", 1)[0]
assert "BLOOD_EMERALD_AXE.get()" not in combat_tab
assert "BLOOD_EMERALD_AXE.get()" in items_tab
"""
if "mod_version=0.4.2" not in source:
    raise SystemExit("Validator still does not expect mod_version=0.4.2")
validator.write_text(source, encoding="utf-8")
# Use the Minecraft 1.20.1 GameType lookup method.
for relative in (
    "arena/ArenaWaveManager.java",
    "arena/ArenaEvents.java",
):
    java_file = root / "src/main/java/com/makarkondrayenkosalym/gladiators" / relative
    java_source = java_file.read_text(encoding="utf-8")
    java_source = java_source.replace("GameType.getById(", "GameType.byId(")
    java_file.write_text(java_source, encoding="utf-8")

# Remove the superseded inline full-team-wipe branch; keep the helper-based branch.
wave_manager = root / "src/main/java/com/makarkondrayenkosalym/gladiators/arena/ArenaWaveManager.java"
wave_source = wave_manager.read_text(encoding="utf-8")
redundant_wipe_block = """        if (alive > 0 && inside.isEmpty() && allOnlineParticipantsEliminated(server, data)) {
            int wipeTicks = data.getEmptyMobTicks() + 20;
            data.setEmptyMobTicks(wipeTicks);
            if (wipeTicks >= TEAM_WIPE_TICKS) {
                stopMobs(level, data);
                data.retryCurrentWave(INTERMISSION_TICKS);
                broadcastParticipants(server, data, Component.literal(
                        "Вся команда выбыла! Волна " + data.getCurrentWave() + " будет повторена через 10 секунд.")
                        .withStyle(ChatFormatting.RED, ChatFormatting.BOLD));
            }
            return;
        }
"""
if redundant_wipe_block in wave_source:
    wave_source = wave_source.replace(redundant_wipe_block, "", 1)
if wave_source.count("if (alive > 0 && inside.isEmpty() && allOnlineParticipantsEliminated(server, data))") != 1:
    raise SystemExit("Expected exactly one full-team-wipe branch after cleanup")
wave_manager.write_text(wave_source, encoding="utf-8")

print("Applied v0.4.2 validator persistence fix")
