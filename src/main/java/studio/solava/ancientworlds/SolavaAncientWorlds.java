package studio.solava.ancientworlds;

import net.fabricmc.api.ModInitializer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import studio.solava.ancientworlds.block.ModBlocks;
import studio.solava.ancientworlds.item.AncientAmuletHandler;
import studio.solava.ancientworlds.item.ModItems;
import studio.solava.ancientworlds.world.ModWorldGen;

public class SolavaAncientWorlds implements ModInitializer {
    public static final String MOD_ID = "solava_ancient_worlds";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

    @Override
    public void onInitialize() {
        ModBlocks.registerAll();
        ModItems.registerAll();
        AncientAmuletHandler.register();
        ModWorldGen.register();
        LOGGER.info(MOD_ID + " initialized");
    }
}
