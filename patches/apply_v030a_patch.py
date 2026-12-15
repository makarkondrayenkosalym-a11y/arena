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
if "Главарь 20-й волны побеждён!" not in events:
    if old_reward not in events:
        raise SystemExit("Coin reward hook was not found for the wave-20 boss reward")
    events = events.replace(old_reward, new_reward, 1)

events_path.write_text(events, encoding="utf-8")

# Count all hostile mob families, not only Monster subclasses. In particular,
# Phantom is an Enemy/FlyingMob and must decrement the wave counter on death.
old_monster_import = "import net.minecraft.world.entity.monster.Monster;\n"
new_hostile_check = (
    "if (!(event.getEntity() instanceof net.minecraft.world.entity.Mob monster) "
    "|| !(monster instanceof net.minecraft.world.entity.monster.Enemy)) return;"
)
old_hostile_check = "if (!(event.getEntity() instanceof Monster monster)) return;"
if old_monster_import in events:
    events = events.replace(old_monster_import, "", 1)
if old_hostile_check in events:
    events = events.replace(old_hostile_check, new_hostile_check, 1)
elif new_hostile_check not in events:
    raise SystemExit("Could not upgrade death handling to all hostile mobs")
events_path.write_text(events, encoding="utf-8")

economy_path = root / "src/main/java/com/makarkondrayenkosalym/gladiators/economy/CoinEconomy.java"
economy = economy_path.read_text(encoding="utf-8")
old_signature = "public static int rewardFor(Monster monster)"
new_signature = "public static int rewardFor(net.minecraft.world.entity.LivingEntity monster)"
if old_signature in economy:
    economy = economy.replace(old_signature, new_signature, 1)
elif new_signature not in economy:
    raise SystemExit("Could not widen kill reward method to LivingEntity")
economy_path.write_text(economy, encoding="utf-8")


validator_path = root / "tools/validate_arena_features.py"
validator = validator_path.read_text(encoding="utf-8")
if 'public static final String WAVE_NUMBER_TAG' not in wave:
    raise SystemExit("Wave tag is not public after the update")
if distance_new not in wave:
    raise SystemExit("Small-arena spawn-distance formula is not installed")
if 'Главарь 20-й волны побеждён!' not in events:
    raise SystemExit("Wave-20 boss reward is not installed")

events_marker = '"ExplosionEvent.Detonate"'
if events_marker not in validator:
    raise SystemExit("Arena validator event marker was not found")
if '"Enemy"' not in validator:
    validator = validator.replace(
        events_marker,
        events_marker + ', "Главарь 20-й волны побеждён!", "WAVE_NUMBER_TAG", "Enemy"',
        1
    )
wave_marker = '"EntityType.ZOMBIE"'
if wave_marker not in validator:
    raise SystemExit("Arena validator wave marker was not found")
economy_marker = '"Ravager", "Witch", "copyAfterDeath"'
if economy_marker not in validator:
    raise SystemExit("Coin economy validator marker was not found")
if '"LivingEntity"' not in validator:
    validator = validator.replace(
        economy_marker,
        economy_marker + ', "LivingEntity", "Phantom", "Slime"',
        1
    )
if '"safeDistance = Math.min(36.0D"' not in validator:
    validator = validator.replace(
        wave_marker,
        '"safeDistance = Math.min(36.0D", ' + wave_marker,
        1
    )
validator_path.write_text(validator, encoding="utf-8")

print("Applied v0.3.0 follow-up: compact-arena spawn radius and wave-20 boss sword reward")
