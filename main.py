import os
import discord
from discord.ext import commands
from keep_alive import keep_alive
import requests
import discord.utils
import time
import datetime
intents = discord.Intents.default() 
token = os.environ['token']
intents.members = True
intents.message_content = True

client = commands.Bot(command_prefix=['>'], intents = intents)

'logc = 1012740628909670566'

@client.command()
async def echo(ctx, *, message):

    name = str(ctx.message.author.name)

    embed=discord.Embed(title="Announcement", description=f'{message} \n \n -*{name}*', color=0xffffff)
    
    await ctx.message.delete()
    await ctx.send(embed=embed)
   
@client.event
async def on_command_error(ctx, error):
  chnl = client.get_channel(1012740628909670566)
  server = ctx.guild.name
  await chnl.send(f"Error in **{server}** made by {ctx.author.mention}. Here is the error: {error}")
  raise error


@client.command()
async def ping(ctx):
  ping = str(round(client.latency*1000))
  embed = discord.Embed(title='Ping!', description='🏓 **Pong!** = '+ping+'!', color=0x292929)
  await ctx.send(embed=embed)

@client.command()
async def timetest(ctx, *, message):

  s = message
  f = time.mktime(datetime.datetime.strptime(s, "%d/%m/%Y").timetuple())
  d = round(int(f))
  await ctx.send(f"<t:{d}>")


@client.command()
@commands.has_role('Moderator')
async def mute(ctx, member: discord.Member, *, reason=None):
  guild = ctx.guild
  embed = discord.Embed(title='Mute', description=f"{member.mention} was muted by {ctx.author.mention}\n reason: {reason}", color=0x292929)

  dm = discord.Embed(title='Muted', description=f"You were muted in {guild}\n for reason: {reason}", color=0x292929)

  
  
  mutedRole = discord.utils.get(guild.roles, name='adiMuted')
  ecoc = discord.utils.get(guild.roles, name='Economy Class')

  logc = client.get_channel(1012740628909670566)
  
  if not mutedRole:
    mutedRole = await guild.create_role(name='adiMuted')

    for channel in guild.channels:
      await channel.set_permissions(mutedRole, speak=False, send_messages=False, read_message_history=True, read_messages=True)
  await member.remove_roles(ecoc, reason=reason)
  await member.add_roles(mutedRole, reason=reason)
  await member.send(embed=dm)
  await logc.send(embed=embed)  


  
  

@client.command()
@commands.has_role('Moderator')
async def unmute(ctx, member: discord.Member):
  guild = ctx.guild

  dm = discord.Embed(title='Unmuted', description=f"You were unmuted in {guild}.", color=0x292929)

  
  embed = discord.Embed(title='Unmute', description=f"{member.mention} was unmuted by {ctx.author.mention}", color=0x292929)
  mutedRole = discord.utils.get(guild.roles, name='adiMuted')
  ecoc = discord.utils.get(guild.roles, name='Economy Class')

  logc = client.get_channel(1012740628909670566)

  await member.remove_roles(mutedRole)
  await member.send(embed=dm)
  await member.add_roles(ecoc)
  await logc.send(embed=embed)
  


@client.command()
@commands.has_permissions(manage_messages=True)
async def kick(ctx, member: discord.Member, *,reason=None):
  guild = ctx.guild
  logc = client.get_channel(1012740628909670566)
  dm = discord.Embed(title='Kicked', description=f"You were unmuted in {guild} for reason {reason}.", color=0x292929) 

  embed = discord.Embed(title='Kick', description=f"{member.mention} was kicked by {ctx.author.mention}\n reason: {reason}", color=0x292929)
  
  await member.send(embed=dm)
  await member.Kick(reason=reason)
  await logc.send(embed=embed)





@client.command()
@commands.has_permissions(manage_messages=True)
async def ban(ctx, member: discord.Member, *,reason=None):

  guild = ctx.guild
  logc = client.get_channel(1012740628909670566)
  dm = discord.Embed(title='Banned', description=f"You were banned from {guild} for reason {reason}.", color=0x292929) 

  embed = discord.Embed(title='Ban', description=f"{member.mention} was banned by {ctx.author.mention}\n reason: {reason}", color=0x292929)

  bembed = discord.Embed(title='Inable',description = 'You cannot do that.',color=0x292929)

  if member.has_role(1012740627320016905,1012740627320016904,1012740627345195061,1012740627345195063):
    msg = ctx.send(embed=bembed)
    time.sleep(2)
    ctx.send(msg)
    await msg.delete()
  
  await member.send(embed=dm)
  await member.ban(reason=reason)
  await logc.send(embed=embed)



  


@client.command()
@commands.has_permissions(manage_messages=True)
async def unban(ctx, user: discord.User):
    logc = client.get_channel(1012740628909670566)
    embed = discord.Embed(title='Ban', description=f"{user.mention} was unbanned by {ctx.author.mention}.", color=0x292929)
    await ctx.guild.unban(user)
    await ctx.send(f"{user.mention} has been unbanned!")
    await logc.send(embed=embed)


































api_key = "27285441c1f5e520461dbd2a8f9380a3"
base_url = "http://api.openweathermap.org/data/2.5/weather?"
@client.command()
async def weather(ctx, *, city: str):
    city_name = city
    complete_url = base_url + "appid=" + api_key + "&q=" + city_name
    response = requests.get(complete_url)
    x = response.json()
    channel = ctx.message.channel
    if x["cod"] != "404":
        async with channel.typing():     
            y = x["main"]
            current_temperature = y["temp"]
            current_temperature_celsiuis = str(round(current_temperature - 273.15))
            current_pressure = y["pressure"]
            current_humidity = y["humidity"]
            z = x["weather"]
            weather_description = z[0]["description"]
            embed = discord.Embed(title=f"Weather in {city_name}",
                              color=ctx.guild.me.top_role.color,
                              timestamp=ctx.message.created_at,)
            embed.add_field(name="Descripition", value=f"**{weather_description}**", inline=False)
            embed.add_field(name="Temperature(C)", value=f"**{current_temperature_celsiuis}°C**", inline=False)
            embed.add_field(name="Humidity(%)", value=f"**{current_humidity}%**", inline=False)
            embed.add_field(name="Atmospheric Pressure(hPa)", value=f"**{current_pressure}hPa**", inline=False)
            embed.set_thumbnail(url="https://i.ibb.co/CMrsxdX/weather.png")
            embed.set_footer(text=f"Requested by {ctx.author.name}")
            await channel.send(embed=embed)
    else:
        await channel.send("City not found.")
keep_alive()
client.run(token)
