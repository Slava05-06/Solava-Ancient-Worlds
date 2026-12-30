import json, os
NS = "solava_ancient_worlds"
R = os.path.join("src", "main", "resources")
def w(p, t):
    f = os.path.join(R, p)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8").write(t)
def j(p, o):
    w(p, json.dumps(o, indent=2, ensure_ascii=False) + "\n")
ores = ["ancient_ore", "crystal_ore", "mythril_ore"]
items = ["ancient_shard", "purified_crystal", "mythril_ingot", "ancient_amulet", "crystal_sword", "mythril_pickaxe"]
hand = ["crystal_sword", "mythril_pickaxe"]
en = {
"block." + NS + ".ancient_ore": "Ancient Ore",
"block." + NS + ".crystal_ore": "Crystal Ore",
"block." + NS + ".mythril_ore": "Mythril Ore",
"item." + NS + ".ancient_shard": "Ancient Shard",
"item." + NS + ".purified_crystal": "Purified Crystal",
"item." + NS + ".mythril_ingot": "Mythril Ingot",
"item." + NS + ".ancient_amulet": "Ancient Amulet",
"item." + NS + ".crystal_sword": "Crystal Sword",
"item." + NS + ".mythril_pickaxe": "Mythril Pickaxe"
}
ru = {
"block." + NS + ".ancient_ore": "Древняя руда",
"block." + NS + ".crystal_ore": "Кристаллическая руда",
"block." + NS + ".mythril_ore": "Мифриловая руда",
"item." + NS + ".ancient_shard": "Древний осколок",
"item." + NS + ".purified_crystal": "Очищенный кристалл",
"item." + NS + ".mythril_ingot": "Мифриловый слиток",
"item." + NS + ".ancient_amulet": "Древний амулет",
"item." + NS + ".crystal_sword": "Кристаллический меч",
"item." + NS + ".mythril_pickaxe": "Мифриловая кирка"
}
j("assets/" + NS + "/lang/en_us.json", en)
j("assets/" + NS + "/lang/ru_ru.json", ru)
for n in ores:
    j("assets/" + NS + "/blockstates/" + n + ".json", {"variants": {"": {"model": NS + ":block/" + n}}})
    j("assets/" + NS + "/models/block/" + n + ".json", {"parent": "minecraft:block/cube_all", "textures": {"all": NS + ":block/" + n}})
    j("assets/" + NS + "/items/" + n + ".json", {"model": {"type": "minecraft:model", "model": NS + ":block/" + n}})
for n in items:
    kind = "handheld" if n in hand else "generated"
    j("assets/" + NS + "/items/" + n + ".json", {"model": {"type": "minecraft:model", "model": NS + ":item/" + n}})
    j("assets/" + NS + "/models/item/" + n + ".json", {"parent": "minecraft:item/" + kind, "textures": {"layer0": NS + ":item/" + n}})
for n in ores:
    j("data/" + NS + "/loot_table/blocks/" + n + ".json", {"type": "minecraft:block", "pools": [{"rolls": 1, "bonus_rolls": 0, "entries": [{"type": "minecraft:item", "name": NS + ":" + n}], "conditions": [{"condition": "minecraft:survives_explosion"}]}]})
j("data/minecraft/tags/block/mineable/pickaxe.json", {"replace": False, "values": [NS + ":" + n for n in ores]})
j("data/minecraft/tags/block/needs_stone_tool.json", {"replace": False, "values": [NS + ":ancient_ore", NS + ":crystal_ore"]})
j("data/minecraft/tags/block/needs_iron_tool.json", {"replace": False, "values": [NS + ":mythril_ore"]})
j("data/" + NS + "/tags/item/crystal_repairs.json", {"replace": False, "values": [NS + ":purified_crystal"]})
j("data/" + NS + "/tags/item/mythril_repairs.json", {"replace": False, "values": [NS + ":mythril_ingot"]})
for n, res in [("ancient_ore", "ancient_shard"), ("crystal_ore", "purified_crystal"), ("mythril_ore", "mythril_ingot")]:
    j("data/" + NS + "/recipe/" + n + "_smelting.json", {"type": "minecraft:smelting", "category": "misc", "ingredient": {"item": NS + ":" + n}, "result": {"id": NS + ":" + res, "count": 1}, "experience": 0.7, "cookingtime": 200})
    j("data/" + NS + "/recipe/" + n + "_blasting.json", {"type": "minecraft:blasting", "category": "misc", "ingredient": {"item": NS + ":" + n}, "result": {"id": NS + ":" + res, "count": 1}, "experience": 0.7, "cookingtime": 100})
j("data/" + NS + "/recipe/ancient_amulet.json", {"type": "minecraft:crafting_shaped", "category": "equipment", "pattern": [" C ", "SGS", " C "], "key": {"C": {"item": NS + ":purified_crystal"}, "S": {"item": NS + ":ancient_shard"}, "G": {"item": "minecraft:gold_ingot"}, "I": {"item": NS + ":mythril_ingot"}}, "result": {"id": NS + ":ancient_amulet", "count": 1}})
j("data/" + NS + "/recipe/crystal_sword.json", {"type": "minecraft:crafting_shaped", "category": "equipment", "pattern": ["C", "C", "S"], "key": {"C": {"item": NS + ":purified_crystal"}, "S": {"item": "minecraft:stick"}}, "result": {"id": NS + ":crystal_sword", "count": 1}})
j("data/" + NS + "/recipe/mythril_pickaxe.json", {"type": "minecraft:crafting_shaped", "category": "equipment", "pattern": ["III", " S ", " S "], "key": {"I": {"item": NS + ":mythril_ingot"}, "S": {"item": "minecraft:stick"}}, "result": {"id": NS + ":mythril_pickaxe", "count": 1}})
cfg = {"ancient_ore": ("minecraft:stone_ore_replaceables", 8, 12, -64, 40), "crystal_ore": ("minecraft:stone_ore_replaceables", 6, 8, -32, 64), "mythril_ore": ("minecraft:base_stone_nether", 6, 10, 10, 110)}
for n, (tag, size, count, ymin, ymax) in cfg.items():
    j("data/" + NS + "/worldgen/configured_feature/" + n + ".json", {"type": "minecraft:ore", "config": {"size": size, "discard_chance_on_air_exposure": 0.0, "targets": [{"state": {"Name": NS + ":" + n}, "target": {"predicate_type": "minecraft:tag_match", "tag": tag}}]}})
    j("data/" + NS + "/worldgen/placed_feature/" + n + ".json", {"feature": NS + ":" + n, "placement": [{"type": "minecraft:count", "count": count}, {"type": "minecraft:in_square"}, {"type": "minecraft:height_range", "distribution": {"type": "minecraft:trapezoid", "min_inclusive": {"absolute": ymin}, "max_inclusive": {"absolute": ymax}}}, {"type": "minecraft:biome"}]})
print("GENERATED", sum(len(fs) for _, _, fs in os.walk(os.path.join(R, "assets"))) + sum(len(fs) for _, _, fs in os.walk(os.path.join(R, "data"))))
