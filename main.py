#環境変数読み込み
from dotenv import load_dotenv
load_dotenv()

import os
import random
import discord
from discord.ext import commands
from dotenv import load_dotenv

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

class MyBot(commands.Bot):
    async def setup_hook(self):
        await self.tree.sync()

bot = MyBot(
    command_prefix="+",
    intents=intents,
)

@bot.event
async def on_ready():
    print(f"ログインしました: {bot.user}")

@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    if bot.user in message.mentions:
        responses = [
            "ｱｵｰﾝ?",
            "ｱ!",
            "ｱ! ｱ!",
            "ﾆｬ!",
            "ﾆｬﾆｬ!",
            "ｱｵｰﾝ",
            "ﾆｬｵｰﾝ",
            "ｱ",
            "ｳｰ",
            "ｱｵ?",
            "ｵｳ?"
        ]
        await message.reply(random.choice(responses))

    await bot.process_commands(message)


TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN が設定されていません")

bot.run(TOKEN) #botを起動
