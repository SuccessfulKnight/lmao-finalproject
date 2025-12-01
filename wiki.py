import discord
import requests
import json
import random
from blackjack import play_blackjack

class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged on as {self.user}!')

    async def on_message(self, message):
        if message.author == self.user:
            return

        if message.content.startswith('$blackjack'):
            await play_blackjack(message.channel, self)
        

intents = discord.Intents.default()
intents.message_content = True
client = MyClient(intents=intents)
client.run('MTQ0NTE3NDUwMjU5NzA2NjgyNg.GUsHeO.7D5te_3y5Dl7uUayXfjmXGGxIUmC7kpFszE6pU')