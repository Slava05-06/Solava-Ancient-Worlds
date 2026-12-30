package studio.solava.ancientworlds.block;

import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.material.MapColor;
import studio.solava.ancientworlds.SolavaAncientWorlds;

public final class ModBlocks {
    private ModBlocks() {
    }

    public static final Block ANCIENT_ORE = new Block(BlockBehaviour.Properties.of()
            .mapColor(MapColor.STONE)
            .requiresCorrectToolForDrops()
            .strength(3.0F, 3.0F)
            .sound(SoundType.STONE));

    public static final Block CRYSTAL_ORE = new Block(BlockBehaviour.Properties.of()
            .mapColor(MapColor.DIAMOND)
            .requiresCorrectToolForDrops()
            .strength(4.0F, 4.0F)
            .sound(SoundType.AMETHYST));

    public static final Block MYTHRIL_ORE = new Block(BlockBehaviour.Properties.of()
            .mapColor(MapColor.COLOR_ORANGE)
            .requiresCorrectToolForDrops()
            .strength(4.0F, 5.0F)
            .sound(SoundType.NETHERRACK));

    public static void registerAll() {
        registerBlock("ancient_ore", ANCIENT_ORE);
        registerBlock("crystal_ore", CRYSTAL_ORE);
        registerBlock("mythril_ore", MYTHRIL_ORE);
    }

    private static void registerBlock(String path, Block block) {
        ResourceLocation id = ResourceLocation.fromNamespaceAndPath(SolavaAncientWorlds.MOD_ID, path);
        Registry.register(BuiltInRegistries.BLOCK, id, block);
        Registry.register(BuiltInRegistries.ITEM, id, new BlockItem(block, new Item.Properties()));
    }
}
