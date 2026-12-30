package studio.solava.ancientworlds.item;

import java.util.List;

import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;

public final class AncientAmuletHandler {
    private AncientAmuletHandler() {
    }

    private static final int REFRESH_INTERVAL_TICKS = 100;
    private static final int EFFECT_DURATION_TICKS = 400;
    private static int tickCounter = 0;

    public static void register() {
        ServerTickEvents.END_SERVER_TICK.register(AncientAmuletHandler::onServerTick);
    }

    private static void onServerTick(MinecraftServer server) {
        tickCounter++;
        if (tickCounter < REFRESH_INTERVAL_TICKS) {
            return;
        }
        tickCounter = 0;
        List<ServerPlayer> players = server.getPlayerList().getPlayers();
        for (ServerPlayer player : players) {
            if (hasAmulet(player)) {
                player.addEffect(new MobEffectInstance(MobEffects.NIGHT_VISION, EFFECT_DURATION_TICKS, 0, false, false, false));
            }
        }
    }

    private static boolean hasAmulet(Player player) {
        return containsAmulet(player.getInventory().items)
                || containsAmulet(player.getInventory().offhand);
    }

    private static boolean containsAmulet(List<ItemStack> stacks) {
        for (ItemStack stack : stacks) {
            if (stack.is(ModItems.ANCIENT_AMULET)) {
                return true;
            }
        }
        return false;
    }
}
