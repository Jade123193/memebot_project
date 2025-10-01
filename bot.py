#!/usr/bin/env python3
import json
import os
import discord
import requests
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

discord_token = os.getenv("DISCORD_TOKEN")


def get_meme():
    response = requests.get("https://meme-api.com/gimme")
    json_data = json.loads(response.text)
    return json_data['url']


class MyClient(discord.Client):
    async def on_ready(self):
        print('Logged on as {0}!'.format(self.user))

    async def on_message(self, message):
        # don't respond to ourselves
        if message.author == self.user:
            return
        if message.content.startswith('$meme'):
            await message.channel.send(get_meme())


intents = discord.Intents.default()
intents.message_content = True  # Enable the message content intent

client = MyClient(intents=intents)
# Replace with your bot's token
client.run(discord_token)
