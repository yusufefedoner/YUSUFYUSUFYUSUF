import discord
from discord.ext import commands
import requests
import json
import base64

# -------- Reve API SINIFI --------
class ReveAPI:
    def __init__(self, api_key, base_url="https://api.reve.com/v1"):
        self.api_key = api_key
        self.base_url = base_url

        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

    def generate_image(self, prompt):
        payload = {
            "prompt": prompt,
            "aspect_ratio": "16:9",
            "version": "latest"
        }

        response = requests.post(
            f"{self.base_url}/image/create",
            headers=self.headers,
            json=payload
        )

        result = response.json()

        if result.get("image"):
            image_data = base64.b64decode(result["image"])

            with open("image.png", "wb") as f:
                f.write(image_data)

            return "image.png"

        return None


# -------- DISCORD BOT --------
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# mesaj işleyici
@bot.event
async def on_message(message):

    if message.author == bot.user:
        return

    prompt = message.content

    # ReveAPI sınıfından örnek oluştur
    api = ReveAPI(api_key="BURAYA_REVE_API_KEY")

    # görsel üret
    image_path = api.generate_image(prompt)

    if image_path:
        await message.channel.send(file=discord.File(image_path))
    else:
        await message.channel.send("Görsel oluşturulamadı.")

# botu çalıştır
bot.run("BURAYA_DISCORD_BOT_TOKEN")
