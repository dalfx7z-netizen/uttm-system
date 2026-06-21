import discord
from discord.ext import commands
import random
import asyncio
import json
import os

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

# ====================== SIMPLE UNDERTALE BOT ======================

class Player:
    def __init__(self, user):
        self.user = user
        self.name = user.display_name
        self.hp = 20
        self.max_hp = 20
        self.inventory = ["Cinnamon Bun"]

class Party:
    def __init__(self):
        self.players = []
        self.in_battle = False

    def add_player(self, player):
        if len(self.players) < 4:
            self.players.append(player)

party = Party()

@bot.event
async def on_ready():
    print(f"{bot.user} is online!")
    print("Commands: !join, !battle, !duel @user, !inventory, !help")

@bot.command()
async def join(ctx):
    player = next((p for p in party.players if p.user.id == ctx.author.id), None)
    if player:
        await ctx.send("You're already in the party!")
    else:
        party.add_player(Player(ctx.author))
        await ctx.send(f"✅ **{ctx.author.display_name}** joined the party!")

@bot.command()
async def battle(ctx):
    if not party.players:
        return await ctx.send("Do `!join` first!")
    if party.in_battle:
        return await ctx.send("Battle already happening!")
    
    party.in_battle = True
    await ctx.send("⚔️ **A wild monster appeared!** Reply with: `Attack`, `Act`, `Item`, or `Mercy`")

@bot.command()
async def duel(ctx, member: discord.Member):
    await ctx.send(f"⚔️ {ctx.author.display_name} challenged {member.display_name} to a duel!\n"
                   "This feature is coming soon - use `!battle` for now.")

@bot.command()
async def inventory(ctx):
    player = next((p for p in party.players if p.user.id == ctx.author.id), None)
    if player:
        await ctx.send(f"**{player.name}'s Inventory:**\n" + "\n".join(player.inventory))
    else:
        await ctx.send("You're not in the party! Use `!join`")

@bot.command()
async def help(ctx):
    await ctx.send("""**Undertale Bot Commands:**
`!join` - Join the party
`!battle` - Start a battle
`!inventory` - Check your items
`!duel @user` - Challenge someone (WIP)
`!help` - This message""")

# ============== PUT YOUR TOKEN HERE ==============
bot.run("MTUxODM4ODYyMjE3NTI0NDMxOA.GiI0V7.8XzeA_c7o72TFoCqFiaY-_-01ZC8mParaiYMjA")   # ←←← CHANGE THIS