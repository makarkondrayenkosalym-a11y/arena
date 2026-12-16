#!/usr/bin/env python3
"""Gladiators v0.4.6: seat held weapons correctly and polish shop feedback."""
import json
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
model_dir = root / "src/main/resources/assets/gladiators/models/item"

# v0.4.5 lowered the models but retained their old display rotations. The axe
# was still rolled toward the wielder. This release lowers the grip pivot
# further and turns the cutting face outward. All non-held contexts are kept.
POSES = {
    "fork": {
        "firstperson_righthand": {"y": 0.25},
        "firstperson_lefthand": {"y": 0.25},
        "thirdperson_righthand": {"y": 0.45},
        "thirdperson_lefthand": {"y": 0.45},
    },
    "blood_emerald_axe": {
        "firstperson_righthand": {"y": 0.25, "rotation": [0, 115, 0]},
        "firstperson_lefthand": {"y": 0.25, "rotation": [0, -115, 0]},
        "thirdperson_righthand": {"y": 0.45, "rotation": [0, -70, 0]},
        "thirdperson_lefthand": {"y": 0.45, "rotation": [0, 70, 0]},
    },
}

EXPECTED_OLD_Y = {
    "fork": {"firstperson": 1.55, "thirdperson": 1.90},
    "blood_emerald_axe": {"firstperson": 1.80, "thirdperson": 2.10},
}

for item_name, contexts in POSES.items():
    path = model_dir / (item_name + ".json")
    if not path.is_file():
        raise SystemExit("Missing item model: " + str(path))
    model = json.loads(path.read_text(encoding="utf-8"))
    display = model.get("display")
    if not isinstance(display, dict):
        raise SystemExit("Missing display section in " + item_name + ".json")

    # Guard against applying the patch to an unexpected or already modified
    # source tree. v0.4.5 is the only supported parent release.
    for view, expected_y in EXPECTED_OLD_Y[item_name].items():
        context = view + "_righthand"
        actual_y = display.get(context, {}).get("translation", [None, None, None])[1]
        if actual_y != expected_y:
            raise SystemExit(
                f"Unexpected {item_name}.{context} Y={actual_y}; expected v0.4.5 value {expected_y}"
            )

    for context, settings in contexts.items():
        transform = display.get(context)
        if not isinstance(transform, dict):
            raise SystemExit(f"Missing {item_name}.display.{context}")
        translation = transform.get("translation")
        if not isinstance(translation, list) or len(translation) != 3:
            raise SystemExit(f"Invalid translation in {item_name}.display.{context}")

        # Only lower the grip pivot; keep the existing X/Z hand placement.
        translation[1] = settings["y"]
        if "rotation" in settings:
            transform["rotation"] = settings["rotation"]

    path.write_text(json.dumps(model, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# 2) Refine the B-shop: show the hovered item's full name/price/affordability,
#    center price labels, and make the close-key hint explicit.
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

        ShopMenu.ShopOffer hoveredOffer = null;
        for (int slot = 0; slot < 14; slot++) {
            int cardX = 12 + (slot % 4) * 40;
            int cardY = 54 + (slot / 4) * 26;
            if (mouseX >= cardX && mouseX < cardX + 38
                    && mouseY >= cardY && mouseY < cardY + 24) {
                hoveredOffer = this.menu.getOffer(slot);
                break;
            }
        }

        if (hoveredOffer == null) {
            graphics.drawString(this.font, "Нажми на предмет, чтобы купить", 8, 48,
                    0xFFCBD4DE, false);
        } else {
            boolean affordable = this.menu.getCoins() >= hoveredOffer.price();
            String itemName = this.font.plainSubstrByWidth(
                    hoveredOffer.item().getHoverName().getString(), 105);
            String details = itemName + " · " + hoveredOffer.price() + " коинов";
            graphics.drawString(this.font, details, 8, 48,
                    affordable ? 0xFF98E0A7 : 0xFFFF8989, false);
        }

        for (int slot = 0; slot < 14; slot++) {
            ShopMenu.ShopOffer offer = this.menu.getOffer(slot);
            if (offer == null) {
                continue;
            }
            String price = offer.price() + "c";
            int priceX = 14 + (slot % 4) * 40 + (38 - this.font.width(price)) / 2;
            int priceY = 55 + (slot / 4) * 26 + 18;
            int priceColor = this.menu.getCoins() >= offer.price()
                    ? 0xFFFFD36B : 0xFFFF7777;
            graphics.drawString(this.font, price, priceX, priceY, priceColor, false);
        }

        graphics.drawString(this.font, "ИНВЕНТАРЬ", 8, 160, 0xFFE1E7EC, false);
        graphics.drawString(this.font, "B — закрыть магазин", 8, 246,
                0xFF9EADB9, false);
    }
}
"""
screen_file.write_text(screen_source, encoding="utf-8")

# 3) Add a subtle purchase confirmation sound without changing server-side
#    coin checks, inventory delivery, or prices.
menu_file = root / "src/main/java/com/makarkondrayenkosalym/gladiators/menu/ShopMenu.java"
menu = menu_file.read_text(encoding="utf-8")
if "SoundEvents.EXPERIENCE_ORB_PICKUP" not in menu:
    import_marker = "import net.minecraft.network.chat.Component;\n"
    if import_marker not in menu:
        raise SystemExit("Cannot find ShopMenu import insertion point")
    menu = menu.replace(
        import_marker,
        import_marker + "import net.minecraft.sounds.SoundEvents;\nimport net.minecraft.sounds.SoundSource;\n",
        1,
    )
    purchase_marker = (
        "        player.displayClientMessage(Component.literal(\"Куплено: \" + offer.item().getHoverName().getString()\n"
        "                + \" за \" + offer.price() + \" коинов.\"), true);\n"
        "        broadcastChanges();"
    )
    purchase_replacement = (
        "        player.displayClientMessage(Component.literal(\"Куплено: \" + offer.item().getHoverName().getString()\n"
        "                + \" за \" + offer.price() + \" коинов.\"), true);\n"
        "        player.level().playSound(null, player.blockPosition(), SoundEvents.EXPERIENCE_ORB_PICKUP,\n"
        "                SoundSource.PLAYERS, 0.65F, 1.15F);\n"
        "        broadcastChanges();"
    )
    if purchase_marker not in menu:
        raise SystemExit("Cannot find successful purchase feedback block in ShopMenu.java")
    menu = menu.replace(purchase_marker, purchase_replacement, 1)
    menu_file.write_text(menu, encoding="utf-8")

# 4) Bump the mod version.
properties = root / "gradle.properties"
props = properties.read_text(encoding="utf-8")
updated, count = re.subn(r"(?m)^mod_version=0\.4\.5$", "mod_version=0.4.6", props)
if count != 1:
    raise SystemExit(f"Expected one mod_version=0.4.5 setting, found {count}")
properties.write_text(updated, encoding="utf-8")

# 5) Keep source regression tests aligned with the release.
validator = root / "tools/validate_arena_features.py"
checks = validator.read_text(encoding="utf-8")
checks, count = re.subn(r"mod_version=0\.4\.5", "mod_version=0.4.6", checks, count=1)
if count != 1:
    raise SystemExit("Could not bump arena validator version to 0.4.6")

# Update the v0.4.5 pose assertions before adding the new expectations.
for old_value, new_value in (
    ("== 1.55", "== 0.25"),
    ("== 1.90", "== 0.45"),
    ("== 1.80", "== 0.25"),
    ("== 2.10", "== 0.45"),
):
    if old_value not in checks:
        raise SystemExit("Could not find the v0.4.5 pose assertion " + old_value)
    checks = checks.replace(old_value, new_value)

if "v0.4.6 weapon pose and shop polish checks" not in checks:
    checks += """
# v0.4.6 weapon pose and shop polish checks
import json as _json
_fork_v046 = _json.loads((ROOT / "src/main/resources/assets/gladiators/models/item/fork.json").read_text(encoding="utf-8"))["display"]
_axe_v046 = _json.loads((ROOT / "src/main/resources/assets/gladiators/models/item/blood_emerald_axe.json").read_text(encoding="utf-8"))["display"]
for _context in ("firstperson_righthand", "firstperson_lefthand"):
    assert _fork_v046[_context]["translation"][1] == 0.25
    assert _axe_v046[_context]["translation"][1] == 0.25
for _context in ("thirdperson_righthand", "thirdperson_lefthand"):
    assert _fork_v046[_context]["translation"][1] == 0.45
    assert _axe_v046[_context]["translation"][1] == 0.45
assert _axe_v046["firstperson_righthand"]["rotation"] == [0, 115, 0]
assert _axe_v046["firstperson_lefthand"]["rotation"] == [0, -115, 0]
assert _axe_v046["thirdperson_righthand"]["rotation"] == [0, -70, 0]
assert _axe_v046["thirdperson_lefthand"]["rotation"] == [0, 70, 0]
_shop_screen_v046 = (JAVA / "menu/ShopScreen.java").read_text(encoding="utf-8")
_shop_menu_v046 = (JAVA / "menu/ShopMenu.java").read_text(encoding="utf-8")
assert "plainSubstrByWidth" in _shop_screen_v046
assert "коинов" in _shop_screen_v046
assert "B — закрыть магазин" in _shop_screen_v046
assert "SoundEvents.EXPERIENCE_ORB_PICKUP" in _shop_menu_v046
"""
validator.write_text(checks, encoding="utf-8")

print("Applied Gladiators v0.4.6: lowered Fork and Blood Emerald Axe, turned the axe cutting face outward, added hovered shop price/status and purchase sound.")
