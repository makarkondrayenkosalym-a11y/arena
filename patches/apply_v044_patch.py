#!/usr/bin/env python3
"""Gladiators v0.4.4: reliable enclosed-arena mob spawns and usable B shop."""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()

def replace_method(source: str, signature: str, replacement: str) -> str:
    start = source.find(signature)
    if start < 0:
        raise SystemExit("Missing Java method signature: " + signature)
    opening = source.find("{", start)
    if opening < 0:
        raise SystemExit("Missing method body: " + signature)
    depth = 0
    in_string = False
    in_char = False
    escaped = False
    line_comment = False
    block_comment = False
    i = opening
    while i < len(source):
        c = source[i]
        n = source[i + 1] if i + 1 < len(source) else ""
        if line_comment:
            if c == "\n":
                line_comment = False
        elif block_comment:
            if c == "*" and n == "/":
                block_comment = False
                i += 1
        elif in_string or in_char:
            if escaped:
                escaped = False
            elif c == "\\":
                escaped = True
            elif in_string and c == '"':
                in_string = False
            elif in_char and c == "'":
                in_char = False
        elif c == "/" and n == "/":
            line_comment = True
            i += 1
        elif c == "/" and n == "*":
            block_comment = True
            i += 1
        elif c == '"':
            in_string = True
        elif c == "'":
            in_char = True
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return source[:start] + replacement + source[i + 1:]
        i += 1
    raise SystemExit("Unclosed method body: " + signature)

# 1) Rebuild the wave start path so a failed placement can never count as a cleared wave.
wave_file = root / "src/main/java/com/makarkondrayenkosalym/gladiators/arena/ArenaWaveManager.java"
if not wave_file.is_file():
    raise SystemExit("Missing ArenaWaveManager.java")
wave = wave_file.read_text(encoding="utf-8")
package_decl = "package com.makarkondrayenkosalym.gladiators.arena;"
if package_decl not in wave:
    raise SystemExit("Cannot find ArenaWaveManager package declaration")
wave = wave.replace(
    package_decl,
    package_decl + "\n\nimport net.minecraft.world.entity.EntityType;\nimport net.minecraft.world.level.block.state.BlockState;",
    1,
)

start_next_wave = r"""    private static void startNextWave(MinecraftServer server, ServerLevel level, ArenaSavedData data) {
        reviveSpectatorParticipants(server, level, data);
        List<ServerPlayer> players = playersInArena(server, level, data);
        if (players.isEmpty()) {
            return;
        }

        int wave = data.isRetryingWave()
                ? Math.max(1, data.getCurrentWave())
                : data.getCurrentWave() + 1;

        data.clearParticipants();
        for (ServerPlayer player : players) {
            data.addParticipant(player.getUUID());
            CoinEconomy.ensureStarterKit(player);
        }

        data.beginWave(wave);
        int playerBonus = Math.min(6, Math.max(0, players.size() - 1) * 2);
        int waveSize = Math.min(32, 4 + wave + playerBonus);
        int spawned = 0;

        for (int i = 0; i < waveSize; i++) {
            if (spawnWaveMob(level, data, wave, i, players) != null) {
                spawned++;
            }
        }

        if (spawned == 0) {
            // Keep the same wave pending. A placement failure is not a victory.
            data.retryCurrentWave(100);
            for (ServerPlayer player : players) {
                player.sendSystemMessage(Component.literal(
                        "Не удалось найти безопасные точки для врагов внутри арены. "
                                + "Проверяем пол и повторяем волну через 5 секунд."));
            }
            return;
        }

        String message = "Волна " + wave + " началась! Врагов: " + spawned + "/" + waveSize + ".";
        for (ServerPlayer player : players) {
            player.sendSystemMessage(Component.literal(message)
                    .withStyle(ChatFormatting.GOLD, ChatFormatting.BOLD));
            level.sendParticles(ParticleTypes.POOF,
                    player.getX(), player.getY() + 1.0D, player.getZ(),
                    6, 0.35D, 0.35D, 0.35D, 0.02D);
        }
        data.setDirty();
    }"""
wave = replace_method(wave, "private static void startNextWave(", start_next_wave)

# 2) Find spawn floors at the gate's Y or near the active players' feet.
#    Do not use the global heightmap: it chooses roofs in covered arenas.
find_spawn = r"""    private static BlockPos findSpawnPosition(ServerLevel level, ArenaSavedData data,
                                              List<ServerPlayer> players) {
        int width = data.getWidth();
        int depth = data.getDepth();
        if (width < 8 || depth < 8 || players.isEmpty()) {
            return null;
        }

        double minDistance = Math.max(2.0D,
                Math.min(8.0D, Math.min(width, depth) * 0.20D));
        int[] yOffsets = {0, 1, -1, 2, -2, 3, -3, 4, -4, 6, -6, 8, -8, 10, -10};

        // Saved mob gates are preferred. Support markers placed either at
        // the player's feet or directly on the floor block.
        List<BlockPos> gates = data.getMobSpawnPoints();
        if (!gates.isEmpty()) {
            int attempts = Math.max(48, gates.size() * 24);
            for (int attempt = 0; attempt < attempts; attempt++) {
                BlockPos gate = gates.get(level.getRandom().nextInt(gates.size()));
                int x = gate.getX() + level.getRandom().nextInt(5) - 2;
                int z = gate.getZ() + level.getRandom().nextInt(5) - 2;
                if (!data.contains(level, x + 0.5D, z + 0.5D)) {
                    continue;
                }
                for (int yOffset : new int[]{0, 1, -1, 2, -2}) {
                    BlockPos candidate = new BlockPos(x, gate.getY() + yOffset, z);
                    if (hasSafeMobSpawnSpace(level, candidate, players, minDistance)) {
                        return candidate;
                    }
                }
            }
        }

        // Fallback: sample inside the X/Z arena, but search vertically around
        // a real participant instead of trusting the world's highest roof.
        int minX = data.getMinX() + 1;
        int minZ = data.getMinZ() + 1;
        int xRange = Math.max(1, width - 2);
        int zRange = Math.max(1, depth - 2);
        for (int attempt = 0; attempt < 160; attempt++) {
            int x = minX + level.getRandom().nextInt(xRange);
            int z = minZ + level.getRandom().nextInt(zRange);
            if (!data.contains(level, x + 0.5D, z + 0.5D)) {
                continue;
            }

            ServerPlayer anchor = players.get(level.getRandom().nextInt(players.size()));
            int baseY = anchor.blockPosition().getY();
            for (int yOffset : yOffsets) {
                BlockPos candidate = new BlockPos(x, baseY + yOffset, z);
                if (hasSafeMobSpawnSpace(level, candidate, players, minDistance)) {
                    return candidate;
                }
            }
        }
        return null;
    }"""
wave = replace_method(wave, "private static BlockPos findSpawnPosition(", find_spawn)

safe_helper = r"""
    private static boolean hasSafeMobSpawnSpace(ServerLevel level, BlockPos pos,
                                                List<ServerPlayer> players, double minDistance) {
        if (pos.getY() <= level.getMinBuildHeight()
                || pos.getY() + 1 >= level.getMaxBuildHeight()
                || !level.hasChunkAt(pos)
                || !level.hasChunkAt(pos.above())
                || !level.hasChunkAt(pos.below())) {
            return false;
        }

        BlockState feet = level.getBlockState(pos);
        BlockState head = level.getBlockState(pos.above());
        BlockState floor = level.getBlockState(pos.below());

        if (!feet.getCollisionShape(level, pos).isEmpty()
                || !head.getCollisionShape(level, pos.above()).isEmpty()
                || !level.getFluidState(pos).isEmpty()
                || !level.getFluidState(pos.above()).isEmpty()
                || !floor.isFaceSturdy(level, pos.below(), net.minecraft.core.Direction.UP)) {
            return false;
        }

        double minDistanceSquared = minDistance * minDistance;
        double nearestPlayerSquared = Double.MAX_VALUE;
        for (ServerPlayer player : players) {
            double distanceSquared = player.distanceToSqr(
                    pos.getX() + 0.5D, pos.getY(), pos.getZ() + 0.5D);
            nearestPlayerSquared = Math.min(nearestPlayerSquared, distanceSquared);
        }
        return nearestPlayerSquared >= minDistanceSquared;
    }
"""
marker = "    private static boolean tooCloseToPlayers("
if "private static boolean hasSafeMobSpawnSpace(" not in wave:
    if marker not in wave:
        raise SystemExit("Cannot find insertion point for safe spawn validator")
    wave = wave.replace(marker, safe_helper + "\n" + marker, 1)

# 3) Validate the complete mob bounding box before adding it; register only after addFreshEntity succeeds.
spawn_mob = r"""    private static Mob spawnWaveMob(ServerLevel level, ArenaSavedData data, int wave, int index,
                                    List<ServerPlayer> players) {
        BlockPos position = findSpawnPosition(level, data, players);
        if (position == null) {
            return null;
        }

        EntityType<? extends Mob> type = selectEntityType(wave, index);
        Mob mob = type.create(level);
        if (mob == null) {
            return null;
        }

        mob.moveTo(position.getX() + 0.5D, position.getY(), position.getZ() + 0.5D,
                level.getRandom().nextFloat() * 360.0F, 0.0F);
        if (!level.noCollision(mob)) {
            return null;
        }

        tuneMob(mob, wave, index, level);
        mob.getPersistentData().putBoolean(WAVE_MOB_TAG, true);
        mob.getPersistentData().putInt(WAVE_NUMBER_TAG, wave);
        mob.setPersistenceRequired();

        if (!level.addFreshEntity(mob)) {
            return null;
        }
        data.registerWaveMob(mob.getUUID());

        ServerPlayer closest = null;
        double closestDistance = Double.MAX_VALUE;
        for (ServerPlayer player : players) {
            double distance = mob.distanceToSqr(player);
            if (distance < closestDistance) {
                closestDistance = distance;
                closest = player;
            }
        }
        if (closest != null) {
            mob.setTarget(closest);
        }
        return mob;
    }"""
wave = replace_method(wave, "private static Mob spawnWaveMob(", spawn_mob)
if "level.getHeightmap(" in wave[wave.find("private static BlockPos findSpawnPosition("):wave.find("private static boolean hasSafeMobSpawnSpace(")]:
    raise SystemExit("Heightmap is still used by findSpawnPosition")
wave_file.write_text(wave, encoding="utf-8")

# 4) The tab slots were laid out vertically while the screen drew horizontal tabs.
#    Align their real click targets with the visible labels/icons.
menu_file = root / "src/main/java/com/makarkondrayenkosalym/gladiators/menu/ShopMenu.java"
if not menu_file.is_file():
    raise SystemExit("Missing ShopMenu.java")
menu = menu_file.read_text(encoding="utf-8")
marker = "new Slot(tabInventory"
start_slot = menu.find(marker)
if start_slot < 0:
    raise SystemExit("Cannot find the tab inventory slot constructor")
open_paren = menu.find("(", start_slot)
depth = 0
close_paren = -1
for position in range(open_paren, len(menu)):
    if menu[position] == "(":
        depth += 1
    elif menu[position] == ")":
        depth -= 1
        if depth == 0:
            close_paren = position
            break
if close_paren < 0:
    raise SystemExit("Cannot parse tab inventory slot constructor")
argument_text = menu[open_paren + 1:close_paren]
arguments = []
current = []
nested = 0
for character in argument_text:
    if character == "," and nested == 0:
        arguments.append("".join(current).strip())
        current = []
        continue
    if character == "(":
        nested += 1
    elif character == ")":
        nested -= 1
    current.append(character)
arguments.append("".join(current).strip())
if len(arguments) != 4:
    raise SystemExit(f"Unexpected tab slot constructor arguments: {arguments}")
index_expression = arguments[1]
fixed_constructor = (
    "new Slot(" + arguments[0] + ", " + index_expression
    + ", 8 + " + index_expression + " * 55, 25)"
)
menu = menu[:start_slot] + fixed_constructor + menu[close_paren + 1:]
if "8 + " + index_expression + " * 55, 25" not in menu:
    raise SystemExit("Failed to align horizontal tab click targets")
menu_file.write_text(menu, encoding="utf-8")

# 5) Rebuild the B shop screen: clear hierarchy, visible category states,
#    item cards, affordability colors and the existing server-backed slots.
screen_file = root / "src/main/java/com/makarkondrayenkosalym/gladiators/menu/ShopScreen.java"
screen_source = r"""package com.makarkondrayenkosalym.gladiators.menu;

import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.inventory.AbstractContainerScreen;
import net.minecraft.network.chat.Component;
import net.minecraft.world.entity.player.Inventory;

public final class ShopScreen extends AbstractContainerScreen<ShopMenu> {
    public ShopScreen(ShopMenu menu, Inventory inventory, Component title) {
        super(menu, inventory, title);
        this.imageWidth = 176;
        this.imageHeight = 258;
        this.inventoryLabelY = 160;
        this.titleLabelX = 8;
        this.titleLabelY = 7;
    }

    @Override
    protected void renderBg(GuiGraphics graphics, float partialTick, int mouseX, int mouseY) {
        int x = this.leftPos;
        int y = this.topPos;

        // Outer frame and header.
        graphics.fill(x, y, x + 176, y + 258, 0xF5121822);
        graphics.fill(x + 1, y + 1, x + 175, y + 22, 0xFF202C3A);
        graphics.fill(x + 1, y + 22, x + 175, y + 23, 0xFF8A6A36);

        // Three category tabs. Their item slots are positioned directly over these tabs.
        for (int category = 0; category < 3; category++) {
            int tabX = x + 6 + category * 55;
            boolean selected = this.menu.getSelectedCategory() == category;
            int color = selected ? 0xFF526B51 : 0xFF2A3745;
            graphics.fill(tabX, y + 23, tabX + 53, y + 45, color);
            graphics.fill(tabX, y + 23, tabX + 53, y + 24,
                    selected ? 0xFFE7C77B : 0xFF536274);
            graphics.fill(tabX, y + 44, tabX + 53, y + 45, 0xFF111820);
        }

        // Shop inventory panel and individual offer cards.
        graphics.fill(x + 5, y + 48, x + 171, y + 154, 0xFF202A35);
        graphics.fill(x + 6, y + 49, x + 170, y + 50, 0xFF536274);
        for (int slot = 0; slot < 14; slot++) {
            ShopMenu.ShopOffer offer = this.menu.getOffer(slot);
            if (offer == null) {
                continue;
            }
            int cardX = x + 12 + (slot % 4) * 40;
            int cardY = y + 54 + (slot / 4) * 26;
            boolean affordable = this.menu.getCoins() >= offer.price();
            int base = affordable ? 0xFF293B35 : 0xFF3A2D32;
            boolean hovered = mouseX >= cardX && mouseX < cardX + 38
                    && mouseY >= cardY && mouseY < cardY + 24;
            graphics.fill(cardX, cardY, cardX + 38, cardY + 24,
                    hovered ? 0xFF40596A : base);
            graphics.fill(cardX, cardY, cardX + 38, cardY + 1,
                    hovered ? 0xFF9DC3D3 : (affordable ? 0xFF577A65 : 0xFF82545A));
            graphics.fill(cardX, cardY + 23, cardX + 38, cardY + 24, 0xFF111820);
        }

        // Player inventory section.
        graphics.fill(x + 5, y + 158, x + 171, y + 253, 0xFF1D2732);
        graphics.fill(x + 6, y + 170, x + 170, y + 171, 0xFF526071);
        graphics.fill(x + 6, y + 224, x + 170, y + 225, 0xFF526071);
        graphics.fill(x + 1, y + 257, x + 175, y + 258, 0xFF8A6A36);
    }

    @Override
    protected void renderLabels(GuiGraphics graphics, int mouseX, int mouseY) {
        graphics.drawString(this.font, "МАГАЗИН АРЕНЫ", 8, 7, 0xFFF4E7C5, false);
        graphics.drawString(this.font, "Монеты: " + this.menu.getCoins(),
                105, 7, 0xFFFFD36B, false);

        graphics.drawString(this.font, "ОРУЖ.", 28, 30,
                this.menu.getSelectedCategory() == 0 ? 0xFFFFFFFF : 0xFFD4DCE5, false);
        graphics.drawString(this.font, "БРОНЯ", 83, 30,
                this.menu.getSelectedCategory() == 1 ? 0xFFFFFFFF : 0xFFD4DCE5, false);
        graphics.drawString(this.font, "ПРИП.", 138, 30,
                this.menu.getSelectedCategory() == 2 ? 0xFFFFFFFF : 0xFFD4DCE5, false);

        graphics.drawString(this.font, "Нажми на предмет, чтобы купить", 8, 48,
                0xFFCBD4DE, false);

        for (int slot = 0; slot < 14; slot++) {
            ShopMenu.ShopOffer offer = this.menu.getOffer(slot);
            if (offer == null) {
                continue;
            }
            int priceX = 14 + (slot % 4) * 40 + 19;
            int priceY = 55 + (slot / 4) * 26 + 18;
            int priceColor = this.menu.getCoins() >= offer.price()
                    ? 0xFFFFD36B : 0xFFFF7777;
            graphics.drawString(this.font, Integer.toString(offer.price()),
                    priceX, priceY, priceColor, false);
        }

        graphics.drawString(this.font, "ИНВЕНТАРЬ", 8, 160, 0xFFE1E7EC, false);
        graphics.drawString(this.font, "B — открыть магазин между волнами", 8, 246,
                0xFF9EADB9, false);
    }
}
"""
screen_file.write_text(screen_source, encoding="utf-8")

# 6) Bump version and add strong source-level regression checks.
properties = root / "gradle.properties"
props = properties.read_text(encoding="utf-8")
props, version_count = re.subn(r"(?m)^mod_version=0\.4\.3$", "mod_version=0.4.4", props)
if version_count != 1:
    raise SystemExit(f"Expected one mod_version=0.4.3 setting, found {version_count}")
properties.write_text(props, encoding="utf-8")

validator = root / "tools/validate_arena_features.py"
checks = validator.read_text(encoding="utf-8")
checks, validator_version_count = re.subn(r"mod_version=0\.4\.3", "mod_version=0.4.4", checks, count=1)
if validator_version_count != 1:
    raise SystemExit("Could not bump arena validator version to 0.4.4")
legacy_spawn_check = '"safeDistance = Math.min(36.0D",'
if legacy_spawn_check not in checks:
    raise SystemExit("Could not find legacy spawn-validator assertion")
checks = checks.replace(legacy_spawn_check, '"hasSafeMobSpawnSpace",', 1)
legacy_shop_title_check = '"Магазин арены"'
if legacy_shop_title_check not in checks:
    raise SystemExit("Could not find legacy shop title validator assertion")
checks = checks.replace(legacy_shop_title_check, '"МАГАЗИН АРЕНЫ"', 1)
if "v0.4.4 reliable spawn and shop UI checks" not in checks:
    checks += """
# v0.4.4 reliable spawn and shop UI checks
wave_source = (JAVA / "arena/ArenaWaveManager.java").read_text(encoding="utf-8")
find_spawn_source = wave_source.split("private static BlockPos findSpawnPosition(", 1)[1].split(
    "private static boolean hasSafeMobSpawnSpace(", 1
)[0]
assert "Heightmap" not in find_spawn_source and "getHeightmap" not in find_spawn_source
assert "hasSafeMobSpawnSpace" in find_spawn_source
assert "data.retryCurrentWave(100)" in wave_source
assert "spawned == 0" in wave_source
assert "if (!level.noCollision(mob))" in wave_source
shop_menu_source = (JAVA / "menu/ShopMenu.java").read_text(encoding="utf-8")
assert "8 + i * 55, 25" in shop_menu_source
shop_screen_source = (JAVA / "menu/ShopScreen.java").read_text(encoding="utf-8")
assert "Монеты:" in shop_screen_source
assert "0xFFFF7777" in shop_screen_source
"""
validator.write_text(checks, encoding="utf-8")

print("Applied Gladiators v0.4.4: interior-aware mob spawns, failed-wave retry, mob collision check, fixed B-shop tabs and redesigned shop screen.")
