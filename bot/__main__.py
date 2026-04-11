from pyrogram import Client
import config
import os

# බාගත කරන ෆෝල්ඩරය පරීක්ෂාව
if not os.path.isdir("./Downloads"):
    os.makedirs("./Downloads")

plugins = dict(root="plugins")

app = Client(
    "YTdlBOT",
    bot_token=config.BOT_TOKEN,
    api_id=config.APP_ID,
    api_hash=config.API_HASH,
    plugins=plugins,
    workers=100,
    sleep_threshold=60,
    ipv6=False  # මෙය අනිවාර්යයෙන් False කරන්න හෝ මෙම පේළිය ඉවත් කරන්න
)

if __name__ == "__main__":
    print("Connecting to Telegram...")
    app.run()
