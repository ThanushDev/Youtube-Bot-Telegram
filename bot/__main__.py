from pyrogram import Client, idle
import config
import os
from flask import Flask
from threading import Thread

# Render එකට අවශ්‍ය Web Server එක
app_web = Flask(__name__)
@app_web.route('/')
def home():
    return "Bot is Running Successfully!"

def run_web():
    # Render සාමාන්‍යයෙන් PORT එකක් බලාපොරොත්තු වේ
    port = int(os.environ.get("PORT", 8080))
    app_web.run(host="0.0.0.0", port=port)

# Telegram Client එක
plugins = dict(root="plugins")
app = Client(
    "YTdlBOT",
    bot_token=config.BOT_TOKEN,
    api_id=config.APP_ID,
    api_hash=config.API_HASH,
    plugins=plugins,
    sleep_threshold=60
)

if __name__ == "__main__":
    # Web server එක වෙනම Thread එකක පණගන්වනවා
    Thread(target=run_web).start()
    
    print("Bot is starting on Render...")
    app.run()
