import discord

TOKEN = "MTUxNjIxNjY0NTIzOTA0NjE3NA.GWWVYl.qGf2bO2xBd45VP4Hbdhn0ZJmYZT8P46QYHP1j4"

VERIFY_CHANNEL_ID = 1280245462862925875

ROLE_1_ID = 1279932902154698862


intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.reactions = True

client = discord.Client(intents=intents)

@client.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content == "!verifysetup":
        embed = discord.Embed(
            title="Get verified",
            description=(
                "Welkom in mijn Discord Community server! 🎉\n\n"
                "Voor de veiligheid ga je u moeten verifiëren 🛡️\n\n"
                "Klik op ✅ om toegang te krijgen.\n\n"
                "Alvast veel Chat plezier! 🌊"
            ),
            color=discord.Color.teal()
        )

        if message.guild.icon:
            embed.set_thumbnail(url=message.guild.icon.url)

        msg = await message.channel.send(embed=embed)
        await msg.add_reaction("✅")

@client.event
async def on_raw_reaction_add(payload):
    if str(payload.emoji) != "✅":
        return

    guild = client.get_guild(payload.guild_id)
    member = guild.get_member(payload.user_id)

    if member is None or member.bot:
        return

    role1 = guild.get_role(ROLE_1_ID)

    if role1:
        await member.add_roles(role1)

    

    print(f"{member} heeft rollen gekregen.")

client.run(TOKEN)