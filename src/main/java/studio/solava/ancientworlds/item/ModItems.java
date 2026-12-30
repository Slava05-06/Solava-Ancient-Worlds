package studio.solava.ancientworlds.item;

import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.tags.BlockTags;
import net.minecraft.tags.TagKey;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.PickaxeItem;
import net.minecraft.world.item.SwordItem;
import net.minecraft.world.item.ToolMaterial;
import studio.solava.ancientworlds.SolavaAncientWorlds;

public final class ModItems {
    private ModItems() {
    }

    public static final ToolMaterial CRYSTAL_TOOL_MATERIAL = new ToolMaterial(
            BlockTags.INCORRECT_FOR_IRON_TOOL,
            1800,
            8.0F,
            3.0F,
            14,
            TagKey.create(Registries.ITEM,
                    ResourceLocation.fromNamespaceAndPath(SolavaAncientWorlds.MOD_ID, "crystal_repairs")));

    public static final ToolMaterial MYTHRIL_TOOL_MATERIAL = new ToolMaterial(
            BlockTags.INCORRECT_FOR_NETHERITE_TOOL,
            2400,
            9.0F,
            4.0F,
            16,
            TagKey.create(Registries.ITEM,
                    ResourceLocation.fromNamespaceAndPath(SolavaAncientWorlds.MOD_ID, "mythril_repairs")));

    public static final Item ANCIENT_SHARD = new Item(new Item.Properties());
    public static final Item PURIFIED_CRYSTAL = new Item(new Item.Properties());
    public static final Item MYTHRIL_INGOT = new Item(new Item.Properties());
    public static final Item ANCIENT_AMULET = new Item(new Item.Properties().stacksTo(1));
    public static final Item CRYSTAL_SWORD = new SwordItem(CRYSTAL_TOOL_MATERIAL, 5.0F, -2.4F, new Item.Properties());
    public static final Item MYTHRIL_PICKAXE = new PickaxeItem(MYTHRIL_TOOL_MATERIAL, 2.0F, -2.8F, new Item.Properties());

    public static void registerAll() {
        registerItem("ancient_shard", ANCIENT_SHARD);
        registerItem("purified_crystal", PURIFIED_CRYSTAL);
        registerItem("mythril_ingot", MYTHRIL_INGOT);
        registerItem("ancient_amulet", ANCIENT_AMULET);
        registerItem("crystal_sword", CRYSTAL_SWORD);
        registerItem("mythril_pickaxe", MYTHRIL_PICKAXE);
    }

    private static void registerItem(String path, Item item) {
        Registry.register(BuiltInRegistries.ITEM,
                ResourceLocation.fromNamespaceAndPath(SolavaAncientWorlds.MOD_ID, path), item);
    }
}
