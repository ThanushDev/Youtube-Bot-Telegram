from pyrogram import Client
import config
import os

# බාගත කරන ෆෝල්ඩරය නොමැති නම් එය සාදා ගනී
if not os.path.isdir("./Downloads"):
    os.makedirs("./Downloads")

DOWNLOAD_LOCATION = "./Downloads"
BOT_TOKEN = config.BOT_TOKEN
APP_ID = config.APP_ID
API_HASH = config.API_HASH

plugins = dict(root="plugins")

# Client එක සාදන විට sleep_threshold සහ ipv6 පරාමිතීන් එකතු කිරීම
# මගින් වේලාව සම්බන්ධ ගැටලුව බොහෝ දුරට විසඳේ.
app = Client(
    "YTdlBOT",
    bot_token=BOT_TOKEN,
    api_id=APP_ID,
    api_hash=API_HASH,
    plugins=plugins,
    workers=100,
    sleep_threshold=60,
    ipv6=True
)

print("Bot is starting...")
app.run()
