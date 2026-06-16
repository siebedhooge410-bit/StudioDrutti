import discord
from discord.ext import commands
from datetime import timedelta

TOKEN = "MTUxNjIxNjY0NTIzOTA0NjE3NA.GWWVYl.qGf2bO2xBd45VP4Hbdhn0ZJmYZT8P46QYHP1j4"

STAFF_ROLE_ID = 1279932801793396766  # rol die commands mag gebruiken

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

def is_staff():
    async def predicate(ctx):
        return any(role.id == STAFF_ROLE_ID for role in ctx.author.roles)
    return commands.check(predicate)

@bot.event
async def on_ready():
    print(f"Moderatie bot online als {bot.user}")

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CheckFailure):
        await ctx.send("❌ Jij hebt geen permissie voor dit command.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("❌ Je mist iets in je command.")
    else:
        await ctx.send(f"❌ Fout: {error}")

@bot.command()
@is_staff()
async def warn(ctx, member: discord.Member, *, reden="Geen reden"):
    await ctx.send(f"⚠️ {member.mention} heeft een waarschuwing gekregen.\n**Reden:** {reden}")

@bot.command()
@is_staff()
async def kick(ctx, member: discord.Member, *, reden="Geen reden"):
    await member.kick(reason=reden)
    await ctx.send(f"👢 {member} is gekickt.\n**Reden:** {reden}")

@bot.command()
@is_staff()
async def ban(ctx, member: discord.Member, *, reden="Geen reden"):
    await member.ban(reason=reden)
    await ctx.send(f"🔨 {member} is geband.\n**Reden:** {reden}")

@bot.command()
@is_staff()
async def unban(ctx, user_id: int):
    user = await bot.fetch_user(user_id)
    await ctx.guild.unban(user)
    await ctx.send(f"🔓 {user} is geunbanned.")

@bot.command()
@is_staff()
async def timeout(ctx, member: discord.Member, minuten: int, *, reden="Geen reden"):
    await member.timeout(timedelta(minutes=minuten), reason=reden)
    await ctx.send(f"⏳ {member.mention} timeout voor {minuten} minuten.\n**Reden:** {reden}")

@bot.command()
@is_staff()
async def untimeout(ctx, member: discord.Member):
    await member.timeout(None)
    await ctx.send(f"✅ Timeout verwijderd van {member.mention}")

@bot.command()
@is_staff()
async def clear(ctx, aantal: int):
    await ctx.channel.purge(limit=aantal + 1)
    msg = await ctx.send(f"🧹 {aantal} berichten verwijderd.")
    await msg.delete(delay=3)

@bot.command()
async def userinfo(ctx, member: discord.Member = None):
    member = member or ctx.author
    embed = discord.Embed(title=f"Info van {member}", color=discord.Color.blue())
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.add_field(name="Naam", value=member.name, inline=False)
    embed.add_field(name="ID", value=member.id, inline=False)
    embed.add_field(name="Account gemaakt", value=member.created_at.strftime("%d-%m-%Y"), inline=False)
    embed.add_field(name="Server joined", value=member.joined_at.strftime("%d-%m-%Y"), inline=False)
    await ctx.send(embed=embed)

@bot.command()
async def serverinfo(ctx):
    guild = ctx.guild
    embed = discord.Embed(title=guild.name, color=discord.Color.green())
    if guild.icon:
        embed.set_thumbnail(url=guild.icon.url)
    embed.add_field(name="Leden", value=guild.member_count, inline=False)
    embed.add_field(name="Owner", value=guild.owner, inline=False)
    embed.add_field(name="Server gemaakt", value=guild.created_at.strftime("%d-%m-%Y"), inline=False)
    await ctx.send(embed=embed)

@bot.command()
async def helpmod(ctx):
    await ctx.send("""
**Moderatie commands**
`!warn @user reden`
`!kick @user reden`
`!ban @user reden`
`!unban userID`
`!timeout @user minuten reden`
`!untimeout @user`
`!clear aantal`
`!userinfo @user`
`!serverinfo`
""")

bot.run(TOKEN)