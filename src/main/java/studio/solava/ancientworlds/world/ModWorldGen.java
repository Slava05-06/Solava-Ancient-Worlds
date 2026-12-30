package studio.solava.ancientworlds.world;

import net.fabricmc.fabric.api.biome.v1.BiomeModifications;
import net.fabricmc.fabric.api.biome.v1.BiomeSelectors;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.level.levelgen.GenerationStep;
import net.minecraft.world.level.levelgen.placement.PlacedFeature;
import studio.solava.ancientworlds.SolavaAncientWorlds;

public final class ModWorldGen {
    private ModWorldGen() {
    }

    public static void register() {
        ResourceKey<PlacedFeature> ancientOre = placed("ancient_ore");
        ResourceKey<PlacedFeature> crystalOre = placed("crystal_ore");
        ResourceKey<PlacedFeature> mythrilOre = placed("mythril_ore");
        BiomeModifications.addFeature(BiomeSelectors.foundInOverworld(), GenerationStep.Feature.UNDERGROUND_ORES, ancientOre);
        BiomeModifications.addFeature(BiomeSelectors.foundInOverworld(), GenerationStep.Feature.UNDERGROUND_ORES, crystalOre);
        BiomeModifications.addFeature(BiomeSelectors.foundInTheNether(), GenerationStep.Feature.UNDERGROUND_ORES, mythrilOre);
    }

    private static ResourceKey<PlacedFeature> placed(String path) {
        return ResourceKey.create(Registries.PLACED_FEATURE,
                ResourceLocation.fromNamespaceAndPath(SolavaAncientWorlds.MOD_ID, path));
    }
}
