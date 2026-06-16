import discord

TOKEN = "MTUxNjIxNjY0NTIzOTA0NjE3NA.GWWVYl.qGf2bO2xBd45VP4Hbdhn0ZJmYZT8P46QYHP1j4"
LOG_CHANNEL_ID = 1516232964332064886

intents = discord.Intents.all()
client = discord.Client(intents=intents)

async def send_log(guild, title, description, color=discord.Color.blue()):
    channel = guild.get_channel(LOG_CHANNEL_ID)
    if channel:
        embed = discord.Embed(title=title, description=description, color=color)
        await channel.send(embed=embed)

@client.event
async def on_ready():
    print(f"Log bot online als {client.user}")

@client.event
async def on_message_delete(message):
    if message.guild and not message.author.bot:
        await send_log(message.guild, "🗑️ Bericht verwijderd",
                       f"Gebruiker: {message.author.mention}\nKanaal: {message.channel.mention}\nBericht: {message.content}")

@client.event
async def on_message_edit(before, after):
    if before.guild and not before.author.bot and before.content != after.content:
        await send_log(before.guild, "✏️ Bericht aangepast",
                       f"Gebruiker: {before.author.mention}\nKanaal: {before.channel.mention}\nOud: {before.content}\nNieuw: {after.content}")

@client.event
async def on_member_join(member):
    await send_log(member.guild, "✅ Member joined", f"{member.mention} is gejoined.", discord.Color.green())

@client.event
async def on_member_remove(member):
    await send_log(member.guild, "❌ Member left", f"{member} heeft de server verlaten.", discord.Color.red())

@client.event
async def on_member_ban(guild, user):
    await send_log(guild, "🔨 Ban", f"{user} is geband.", discord.Color.red())

@client.event
async def on_member_unban(guild, user):
    await send_log(guild, "🔓 Unban", f"{user} is ge-unbanned.", discord.Color.green())

@client.event
async def on_member_update(before, after):
    if before.nick != after.nick:
        await send_log(after.guild, "📝 Nickname aangepast",
                       f"Gebruiker: {after.mention}\nOud: {before.nick}\nNieuw: {after.nick}")

    old_roles = set(before.roles)
    new_roles = set(after.roles)

    added = new_roles - old_roles
    removed = old_roles - new_roles

    for role in added:
        if role.name != "@everyone":
            await send_log(after.guild, "🎭 Rol gegeven", f"{after.mention} kreeg rol: {role.mention}")

    for role in removed:
        if role.name != "@everyone":
            await send_log(after.guild, "🎭 Rol verwijderd", f"{after.mention} verloor rol: {role.name}")

@client.event
async def on_guild_channel_create(channel):
    await send_log(channel.guild, "📁 Kanaal aangemaakt", f"{channel.mention}")

@client.event
async def on_guild_channel_delete(channel):
    await send_log(channel.guild, "🗑️ Kanaal verwijderd", f"{channel.name}", discord.Color.red())

@client.event
async def on_guild_channel_update(before, after):
    if before.name != after.name:
        await send_log(after.guild, "✏️ Kanaalnaam aangepast",
                       f"Oud: {before.name}\nNieuw: {after.name}")

@client.event
async def on_voice_state_update(member, before, after):
    if before.channel != after.channel:
        if before.channel is None:
            await send_log(member.guild, "🔊 Voice joined", f"{member.mention} joined {after.channel.name}")
        elif after.channel is None:
            await send_log(member.guild, "🔇 Voice left", f"{member.mention} verliet {before.channel.name}")
        else:
            await send_log(member.guild, "🔁 Voice moved", f"{member.mention}: {before.channel.name} → {after.channel.name}")

client.run(TOKEN)