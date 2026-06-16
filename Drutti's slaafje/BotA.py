
import discord


TOKEN = "MTUxNjIxNjY0NTIzOTA0NjE3NA.GWWVYl.qGf2bO2xBd45VP4Hbdhn0ZJmYZT8P46QYHP1j4"
 
WELCOME_CHANNEL_ID = 1279930808450154506 # zet hier kanaal-ID
intents = discord.Intents.default()
intents.members = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot online als {client.user}")

@client.event
async def on_member_join(member):
    channel = client.get_channel(WELCOME_CHANNEL_ID)
    if channel is None:
        return

    embed = discord.Embed(
        title=f"{member.name} just joined the server",
        description=f"Member #{member.guild.member_count}",
        color=discord.Color.blue()
    )

    embed.set_thumbnail(url=member.display_avatar.url)

    await channel.send(
        content=f"{member.mention}, Welkom in Studio Drutti!  Antonio Drutti!",
        embed=embed
    )

client.run(TOKEN)