import discord, xAI, keys

class myClient(discord.Client):
    async def on_ready(self):
        print('Logged in as {0}'.format(self.user))
    
    async def on_message(self, message):
        if (message.author == self.user):
            return
    
        if (message.content.startswith("$testing")):
            await message.channel.send("Yes ts (this) bot is working...")
        
        if (message.content.startswith("$factcheck")):

            uncheckedInfo = message.content
            factChecked = xAI.factChecker(uncheckedInfo)

            if (len(factChecked) > 2000):
                chunks = [factChecked[i:i+1999] for i in range(0, len(factChecked), 1999)]

                for chunk in chunks:
                    await message.reply(chunk)
            else:
                await message.reply(factChecked)
            
        if (message.content.startswith("$genshin")):
            try:
                with open("derrick-rose-lmfao.gif", "rb") as f:
                    gif_file = discord.File(f)
                
                await message.reply(file=gif_file)
            
            except FileNotFoundError:
                await message.reply("Genshin is NOT better than Marvel Rivals")
    
intents = discord.Intents.default()
intents.message_content = True

client = myClient(intents=intents)
key = keys.discord_key()
client.run(key)

