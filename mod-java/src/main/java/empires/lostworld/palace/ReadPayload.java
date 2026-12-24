package empires.lostworld.palace;

import empires.lostworld.EmpiresMod;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.ByteBufCodecs;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;

/** Asks the client to open a book of the palace. The text is in the language files, so everybody reads it in their own language. */
public record ReadPayload(String topic) implements CustomPacketPayload {
    public static final Type<ReadPayload> TYPE = new Type<>(EmpiresMod.id("read"));
    public static final StreamCodec<RegistryFriendlyByteBuf, ReadPayload> CODEC = StreamCodec.composite(ByteBufCodecs.STRING_UTF8, ReadPayload::topic, ReadPayload::new);
    @Override public Type<ReadPayload> type() { return TYPE; }
}
