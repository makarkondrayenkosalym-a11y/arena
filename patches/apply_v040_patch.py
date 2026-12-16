#!/usr/bin/env python3
import json, shutil, sys
from pathlib import Path
root, repo = map(lambda x: Path(x).resolve(), sys.argv[1:3])
props = root / 'gradle.properties'
text = props.read_text(encoding='utf-8')
if 'mod_version=0.4.0' in text:
    raise SystemExit(0)
if 'mod_version=0.3.0' not in text:
    raise SystemExit('Expected v0.3.0 project')
assets = repo / 'patches/user_assets'
source = root / 'docs/models/source'
source.mkdir(parents=True, exist_ok=True)
for name in ('topor.bbmodel', 'topor.png', 'vilka.bbmodel', 'vilka.png'):
    if not (assets / name).is_file(): raise SystemExit('Missing user asset: ' + name)
    shutil.copy2(assets / name, source / name)

sys.path.insert(0, str(root / 'tools'))
from convert_blockbench_item import convert
models = root / 'src/main/resources/assets/gladiators/models/item'
textures = root / 'src/main/resources/assets/gladiators/textures/item'
convert(source/'topor.bbmodel', models/'blood_emerald_axe.json', 'gladiators:item/blood_emerald_axe', scale=1.0, y_offset=-1.3)
convert(source/'vilka.bbmodel', models/'fork.json', 'gladiators:item/fork', scale=1.25, y_offset=-6.75)
shutil.copy2(source/'topor.png', textures/'blood_emerald_axe.png')
shutil.copy2(source/'vilka.png', textures/'fork.png')
def ctx(r,t,s): return {'rotation':r,'translation':t,'scale':[s,s,s]}
for name,display in {
'blood_emerald_axe': {
'gui':ctx([30,225,0],[0,-1.2,0],.96),'ground':{'translation':[0,1,0],'scale':[.48,.48,.48]},'fixed':ctx([0,180,0],[0,0,0],.82),
'thirdperson_righthand':ctx([0,110,-32],[0,2.85,1.25],.98),'thirdperson_lefthand':ctx([0,-110,-32],[0,2.85,1.25],.98),
'firstperson_righthand':ctx([0,-65,22],[1.13,2.55,1.3],.92),'firstperson_lefthand':ctx([0,65,22],[-1.13,2.55,1.3],.92)},
'fork': {'gui':ctx([30,225,0],[0,0,0],1.03),'ground':{'translation':[0,1,0],'scale':[.5,.5,.5]},'fixed':ctx([0,180,0],[0,0,0],.78),
    'thirdperson_righthand':ctx([0,108,-30],[0,2.6,1.35],1.02),'thirdperson_lefthand':ctx([0,-108,-30],[0,2.6,1.35],1.02),
    'firstperson_righthand':ctx([0,-70,24],[1.13,2.35,1.45],1.04),'firstperson_lefthand':ctx([0,70,24],[-1.13,2.35,1.45],1.04)}
}.items():
 p=models/(name+'.json'); d=json.loads(p.read_text(encoding='utf-8')); d['display']=display; p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

base='src/main/java/com/makarkondrayenkosalym/gladiators/'
def edit(path, old, new):
 p=root/path; s=p.read_text(encoding='utf-8')
 if new not in s:
  if old not in s: raise SystemExit('Patch marker missing in '+path+': '+old[:80])
  s=s.replace(old,new,1); p.write_text(s,encoding='utf-8')

edit(base+'registry/ModItems.java', '''    public static final RegistryObject<Item> FLAME_BOSS_SWORD = ITEMS.register("flame_boss_sword", () -> new GladiatorWeaponItem(
            new Item.Properties().stacksTo(1).durability(3200).fireResistant(),
            GladiatorWeaponItem.WeaponType.FLAME_BOSS_SWORD));''', '''    public static final RegistryObject<Item> FLAME_BOSS_SWORD = ITEMS.register("flame_boss_sword", () -> new GladiatorWeaponItem(
            new Item.Properties().stacksTo(1).durability(3200).fireResistant(),
            GladiatorWeaponItem.WeaponType.FLAME_BOSS_SWORD));
    public static final RegistryObject<Item> FORK = ITEMS.register("fork", () -> new GladiatorWeaponItem(
            new Item.Properties().stacksTo(1).durability(110), GladiatorWeaponItem.WeaponType.FORK));
    public static final RegistryObject<Item> BLOOD_EMERALD_AXE = ITEMS.register("blood_emerald_axe", () -> new GladiatorWeaponItem(
            new Item.Properties().stacksTo(1).durability(2100), GladiatorWeaponItem.WeaponType.BLOOD_EMERALD_AXE));''')
edit(base+'registry/ModItems.java','            event.accept(FLAME_BOSS_SWORD.get());','            event.accept(FLAME_BOSS_SWORD.get());\n            event.accept(FORK.get());\n            event.accept(BLOOD_EMERALD_AXE.get());')

wpath=root/(base+'item/GladiatorWeaponItem.java'); w=wpath.read_text(encoding='utf-8')
w=w.replace('import net.minecraft.core.particles.ParticleTypes;','import net.minecraft.core.particles.ParticleTypes;\nimport net.minecraft.core.particles.DustParticleOptions;\nimport org.joml.Vector3f;',1)
w=w.replace('    private static final int FLAME_WAVE_COOLDOWN_TICKS = 20 * 16;','    private static final int FLAME_WAVE_COOLDOWN_TICKS = 20 * 16;\n    private static final int EMERALD_CLEAVE_COOLDOWN_TICKS = 20 * 14;\n    private static final DustParticleOptions BLOOD_DUST = new DustParticleOptions(new Vector3f(0.78F, 0.10F, 0.17F), 1.15F);',1)
needle='''        if (type == WeaponType.FLAME_BOSS_SWORD && isSelected && entity instanceof Player player
                && level instanceof ServerLevel serverLevel && player.tickCount % 8 == 0) {
            Vec3 handPoint = player.position().add(0.0D, player.getBbHeight() * 0.72D, 0.0D)
                    .add(player.getLookAngle().scale(0.42D));
            serverLevel.sendParticles(ParticleTypes.FLAME, handPoint.x, handPoint.y, handPoint.z,
                    2, 0.09D, 0.10D, 0.09D, 0.012D);
            serverLevel.sendParticles(ParticleTypes.SOUL_FIRE_FLAME, handPoint.x, handPoint.y, handPoint.z,
                    1, 0.06D, 0.08D, 0.06D, 0.008D);
        }
'''
w=w.replace(needle,needle+'''        if (type == WeaponType.BLOOD_EMERALD_AXE && isSelected && entity instanceof Player player
                && level instanceof ServerLevel serverLevel && player.tickCount % 10 == 0) {
            Vec3 p = player.position().add(0.0D, player.getBbHeight()*0.70D, 0.0D).add(player.getLookAngle().scale(0.42D));
            serverLevel.sendParticles(BLOOD_DUST,p.x,p.y,p.z,2,0.08D,0.09D,0.08D,0.006D);
            serverLevel.sendParticles(ParticleTypes.HAPPY_VILLAGER,p.x,p.y,p.z,1,0.05D,0.08D,0.05D,0.0D);
        }
''',1)
old='''        if (type != WeaponType.FLAME_BOSS_SWORD) {
            return super.use(level, player, hand);
        }

        if (player.getCooldowns().isOnCooldown(this)) {
            return InteractionResultHolder.fail(stack);
        }

        player.getCooldowns().addCooldown(this, FLAME_WAVE_COOLDOWN_TICKS);
        if (level instanceof ServerLevel serverLevel) {
            castFlameWave(serverLevel, player);
        }
'''
new='''        if (type != WeaponType.FLAME_BOSS_SWORD && type != WeaponType.BLOOD_EMERALD_AXE) return super.use(level, player, hand);
        if (player.getCooldowns().isOnCooldown(this)) return InteractionResultHolder.fail(stack);
        int cooldown = type == WeaponType.FLAME_BOSS_SWORD ? FLAME_WAVE_COOLDOWN_TICKS : EMERALD_CLEAVE_COOLDOWN_TICKS;
        player.getCooldowns().addCooldown(this, cooldown);
        if (level instanceof ServerLevel serverLevel) {
            if (type == WeaponType.FLAME_BOSS_SWORD) castFlameWave(serverLevel, player);
            else castEmeraldCleave(serverLevel, player);
        }
'''
w=w.replace(old,new,1)
w=w.replace('''                case FLAME_BOSS_SWORD -> applyBossSwordHit(stack, target, attacker);
''','''                case FLAME_BOSS_SWORD -> applyBossSwordHit(stack, target, attacker);
                case FORK -> { }
                case BLOOD_EMERALD_AXE -> applyBloodEmeraldAxeHit(stack, target, attacker);
''',1)
w=w.replace('''        if (type == WeaponType.FLAME_BOSS_SWORD) {
            tooltip.add(Component.translatable("tooltip.gladiators.flame_boss_active")
                    .withStyle(ChatFormatting.GOLD));
            tooltip.add(Component.translatable("tooltip.gladiators.flame_boss_passive")
                    .withStyle(ChatFormatting.RED));
        }
''','''        if (type == WeaponType.FLAME_BOSS_SWORD) {
            tooltip.add(Component.translatable("tooltip.gladiators.flame_boss_active").withStyle(ChatFormatting.GOLD));
            tooltip.add(Component.translatable("tooltip.gladiators.flame_boss_passive").withStyle(ChatFormatting.RED));
        }
        if (type == WeaponType.BLOOD_EMERALD_AXE) {
            tooltip.add(Component.translatable("tooltip.gladiators.blood_emerald_axe_active").withStyle(ChatFormatting.GREEN));
            tooltip.add(Component.translatable("tooltip.gladiators.blood_emerald_axe_passive").withStyle(ChatFormatting.RED));
        }
''',1)
methods='''
    private void applyBloodEmeraldAxeHit(ItemStack stack, LivingEntity target, LivingEntity attacker) {
        if (!(attacker instanceof Player) || !(attacker.level() instanceof ServerLevel serverLevel)) return;
        int combo = stack.getOrCreateTag().getInt("BloodEmeraldCombo") + 1;
        if (combo < 3) { stack.getOrCreateTag().putInt("BloodEmeraldCombo", combo); return; }
        stack.getOrCreateTag().putInt("BloodEmeraldCombo", 0);
        BleedEffectHandler.apply(target, 80, 0.65F, attacker);
        double y = target.getY() + target.getBbHeight()*0.55D;
        serverLevel.sendParticles(BLOOD_DUST,target.getX(),y,target.getZ(),16,0.28D,0.34D,0.28D,0.018D);
        serverLevel.sendParticles(ParticleTypes.HAPPY_VILLAGER,target.getX(),y,target.getZ(),6,0.22D,0.28D,0.22D,0.0D);
        serverLevel.playSound(null,target.blockPosition(),SoundEvents.PLAYER_ATTACK_CRIT,SoundSource.PLAYERS,0.65F,0.82F);
    }

    private void castEmeraldCleave(ServerLevel level, Player player) {
        Vec3 start=player.getEyePosition(), dir=player.getLookAngle().normalize();
        level.playSound(null,player.blockPosition(),SoundEvents.PLAYER_ATTACK_SWEEP,SoundSource.PLAYERS,0.8F,0.85F);
        for(int i=1;i<=12;i+=2){ Vec3 p=start.add(dir.scale(i*0.38D));
            level.sendParticles(BLOOD_DUST,p.x,p.y,p.z,3,0.2D,0.18D,0.2D,0.01D);
            level.sendParticles(ParticleTypes.HAPPY_VILLAGER,p.x,p.y,p.z,1,0.12D,0.14D,0.12D,0.0D); }
        AABB box=player.getBoundingBox().inflate(5.0D,2.0D,5.0D);
        List<LivingEntity> targets=level.getEntitiesOfClass(LivingEntity.class,box,e->e!=player && e.isAlive() && !(e instanceof Player) && !player.isAlliedTo(e));
        targets.sort(java.util.Comparator.comparingDouble(player::distanceToSqr));
        int hit=0; DamageSource source=player.damageSources().playerAttack(player);
        for(LivingEntity target:targets){ Vec3 center=target.position().add(0,target.getBbHeight()*0.5D,0); Vec3 rel=center.subtract(start);
            double along=rel.dot(dir); if(along<0.4D || along>4.65D || center.distanceToSqr(start.add(dir.scale(along)))>3.4D) continue;
            if(target.hurt(source,5.5F)){ target.addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SLOWDOWN,35,0),player);
                target.knockback(0.66D,-dir.x,-dir.z); double y=target.getY()+target.getBbHeight()*0.55D;
                level.sendParticles(BLOOD_DUST,target.getX(),y,target.getZ(),12,0.26D,0.3D,0.26D,0.014D);
                level.sendParticles(ParticleTypes.HAPPY_VILLAGER,target.getX(),y,target.getZ(),5,0.2D,0.24D,0.2D,0.0D);
                if(++hit>=4) break; }
        }
    }

'''
w=w.replace('    private void castFlameWave(ServerLevel level, Player player) {',methods+'    private void castFlameWave(ServerLevel level, Player player) {',1)
w=w.replace('''        FLAME_BOSS_SWORD("flame_boss_sword", 10.5D, 1.10D, 0.0D);
''','''        FLAME_BOSS_SWORD("flame_boss_sword", 10.5D, 1.10D, 0.0D),
        FORK("fork", 2.6D, 2.40D, 0.0D),
        BLOOD_EMERALD_AXE("blood_emerald_axe", 11.0D, 0.85D, 0.0D);
''',1)
wpath.write_text(w,encoding='utf-8')

edit(base+'economy/CoinEconomy.java','ItemStack club = new ItemStack(ModItems.BAT.get());','ItemStack club = new ItemStack(ModItems.FORK.get());')
edit(base+'economy/CoinEconomy.java','club.setHoverName(Component.literal("Дубинка"));','club.setHoverName(Component.literal("Вилка"));')
edit(base+'economy/CoinEconomy.java','Стартовый набор: дубинка и ','Стартовый набор: вилка и ')

p=root/(base+'menu/ShopMenu.java'); s=p.read_text(encoding='utf-8')
s=s.replace('SHOP_SLOTS = 12','SHOP_SLOTS = 14',1).replace('14 + (i % 4) * 40, 34 + (i / 4) * 38','14 + (i % 4) * 40, 30 + (i / 4) * 30',1)
s=s.replace('''        list.add(new ShopOffer(named(new ItemStack(Items.GOLDEN_APPLE), "Золотое яблоко"), 80));
        return list;''','''        list.add(new ShopOffer(named(new ItemStack(Items.GOLDEN_APPLE), "Золотое яблоко"), 80));
        list.add(new ShopOffer(named(new ItemStack(ModItems.FORK.get()), "Вилка"), 4));
        list.add(new ShopOffer(named(new ItemStack(ModItems.BLOOD_EMERALD_AXE.get()), "Топор Кровавого Изумруда"), 260));
        return list;''',1)
p.write_text(s,encoding='utf-8')
p=root/(base+'menu/ShopScreen.java'); s=p.read_text(encoding='utf-8')
s=s.replace('inventoryLabelY = 148','inventoryLabelY = 150').replace('i < 12; i++','i < 14; i++').replace('34 + (i / 4) * 38','30 + (i / 4) * 30').replace('x + 1, y + 20','x + 1, y + 18')
p.write_text(s,encoding='utf-8')

for loc,entries in {
'ru_ru':{'item.gladiators.fork':'Вилка','tooltip.gladiators.fork':'Слабое стартовое оружие. Бьёт быстро, но почти не наносит урона.','item.gladiators.blood_emerald_axe':'Топор Кровавого Изумруда','tooltip.gladiators.blood_emerald_axe':'Тяжёлый редкий топор: сильнее алмазного, но медленнее.','tooltip.gladiators.blood_emerald_axe_active':'ПКМ: Рудный раскол — волна вперёд (перезарядка 14 секунд).','tooltip.gladiators.blood_emerald_axe_passive':'Каждый третий удар вызывает кровотечение.'},
'en_us':{'item.gladiators.fork':'Fork','tooltip.gladiators.fork':'A weak fast starter weapon.','item.gladiators.blood_emerald_axe':'Blood Emerald Axe','tooltip.gladiators.blood_emerald_axe':'A rare heavy axe: hits harder than diamond, but swings more slowly.','tooltip.gladiators.blood_emerald_axe_active':'Right-click: Ore Rift forward cleave (14-second cooldown).','tooltip.gladiators.blood_emerald_axe_passive':'Every third hit causes bleeding.'}
}.items():
 p=root/f'src/main/resources/assets/gladiators/lang/{loc}.json'; d=json.loads(p.read_text(encoding='utf-8')); d.update(entries); p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

p=root/'tools/validate_assets.py'; s=p.read_text(encoding='utf-8')
s=s.replace('    "flame_boss_sword": ("mechboss.bbmodel", "mechboss.png"),','    "flame_boss_sword": ("mechboss.bbmodel", "mechboss.png"),\n    "blood_emerald_axe": ("topor.bbmodel", "topor.png"),\n    "fork": ("vilka.bbmodel", "vilka.png"),',1)
s=s.replace('    assert boss_blade["display"]["firstperson_righthand"]["scale"][0] == 0.68','    assert boss_blade["display"]["firstperson_righthand"]["scale"][0] == 0.68\n    assert len(read_item("blood_emerald_axe")["elements"]) == 62\n    assert len(read_item("fork")["elements"]) == 13',1)
p.write_text(s,encoding='utf-8')
p=root/'tools/validate_arena_features.py'; s=p.read_text(encoding='utf-8').replace('mod_version=0.3.0','mod_version=0.4.0',1).replace('SHOP_SLOTS = 12','SHOP_SLOTS = 14',1)
s=s.replace('require(JAVA / "registry/ModItems.java", ["ARENA_AXE", "ArenaAxeItem"])','require(JAVA / "registry/ModItems.java", ["ARENA_AXE", "ArenaAxeItem", "FORK", "BLOOD_EMERALD_AXE"])',1)
s=s.replace('print("PASS arena: saved selection, commands/help, protected arena blocks, 20-wave mob roster, persistent player coins, live 12-slot shop, menu registration")','require(JAVA / "item/GladiatorWeaponItem.java", ["castEmeraldCleave", "BloodEmeraldCombo", "EMERALD_CLEAVE_COOLDOWN_TICKS"])\nassert \'"item.gladiators.fork"\' in ru and \'"item.gladiators.blood_emerald_axe"\' in ru\nprint("PASS arena: saved selection, wave roster, economy, live 14-slot shop and new weapon skills")',1)
p.write_text(s,encoding='utf-8')
props=props.read_text(encoding='utf-8').replace('mod_version=0.3.0','mod_version=0.4.0',1); (root/'gradle.properties').write_text(props,encoding='utf-8')
print('Applied v0.4.0 weapons patch')
