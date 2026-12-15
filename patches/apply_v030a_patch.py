#!/usr/bin/env python3
"""Small verified follow-up adjustments to the v0.3.0 source bundle."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else None
if root is None or not (root / "gradle.properties").is_file():
    raise SystemExit("Usage: apply_v030a_patch.py <project-dir>")

if "mod_version=0.3.0" not in (root / "gradle.properties").read_text(encoding="utf-8"):
    raise SystemExit("Expected the restored v0.3.0 project")

wave_path = root / "src/main/java/com/makarkondrayenkosalym/gladiators/arena/ArenaWaveManager.java"
wave = wave_path.read_text(encoding="utf-8")
wave_old = 'private static final String WAVE_NUMBER_TAG = "gladiators_arena_wave";'
wave_new = 'public static final String WAVE_NUMBER_TAG = "gladiators_arena_wave";'
if wave_old in wave:
    wave = wave.replace(wave_old, wave_new, 1)
elif wave_new not in wave:
    raise SystemExit("ArenaWaveManager wave-number tag declaration was not found")

distance_old = 'double safeDistance = Math.min(64.0D, Math.max(9.0D, Math.pow(Math.min(width, depth) * 0.45D, 2.0D)));'
distance_new = 'double safeDistance = Math.min(36.0D, Math.max(4.0D, Math.pow(Math.min(width, depth) * 0.30D, 2.0D)));'
if distance_old in wave:
    wave = wave.replace(distance_old, distance_new, 1)
elif distance_new not in wave:
    raise SystemExit("Arena spawn-distance formula was not found")
wave_path.write_text(wave, encoding="utf-8")

events_path = root / "src/main/java/com/makarkondrayenkosalym/gladiators/arena/ArenaEvents.java"
events = events_path.read_text(encoding="utf-8")
old_reward = """        int reward = CoinEconomy.rewardFor(monster);
        CoinEconomy.add(killer, reward);
"""
new_reward = """        int reward = CoinEconomy.rewardFor(monster);
        CoinEconomy.add(killer, reward);

        // The wave-20 Ravager is the first major boss. Its unique reward is
        // intentionally not sold in the regular shop.
        if (wasWaveMob && monster instanceof net.minecraft.world.entity.monster.Ravager
                && monster.getPersistentData().getInt(ArenaWaveManager.WAVE_NUMBER_TAG) == 20) {
            net.minecraft.world.item.ItemStack bossReward = new net.minecraft.world.item.ItemStack(ModItems.FLAME_BOSS_SWORD.get());
            if (!killer.getInventory().add(bossReward)) killer.drop(bossReward, false);
            killer.sendSystemMessage(Component.literal(
                    "Главарь 20-й волны побеждён! Ты получил Клинок Пламенного владыки.")
                    .withStyle(ChatFormatting.GOLD, ChatFormatting.BOLD));
        }
"""
if old_reward in events:
    events = events.replace(old_reward, new_reward, 1)
elif "Главарь 20-й волны побеждён!" not in events:
    raise SystemExit("Coin reward hook was not found for the wave-20 boss reward")
events_path.write_text(events, encoding="utf-8")

validator_path = root / "tools/validate_arena_features.py"
validator = validator_path.read_text(encoding="utf-8")
if 'public static final String WAVE_NUMBER_TAG' not in wave:
    raise SystemExit("Wave tag is not public after the update")
if distance_new not in wave:
    raise SystemExit("Small-arena spawn-distance formula is not installed")
if 'Главарь 20-й волны побеждён!' not in events:
    raise SystemExit("Wave-20 boss reward is not installed")
if '"Ravager", "copyAfterDeath"' in validator:
    validator = validator.replace('"Ravager", "copyAfterDeath"', '"Ravager", "copyAfterDeath"')
if 'Главарь 20-й волны побеждён!' not in validator:
    validator = validator.replace(
        'waves = require(JAVA / "arena/ArenaWaveManager.java", [',
        'events = require(JAVA / "arena/ArenaEvents.java", [\n    "Главарь 20-й волны побеждён!", "WAVE_NUMBER_TAG"\n])\n'
        'waves = require(JAVA / "arena/ArenaWaveManager.java", [\n    "safeDistance = Math.min(36.0D",'
    )
validator_path.write_text(validator, encoding="utf-8")

print("Applied v0.3.0 follow-up: compact-arena spawn radius and wave-20 boss sword reward")
