from pyrogram import Client
import config
import os
import time

# Downloads ෆෝල්ඩරය සෑදීම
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
    ipv6=False
)

async def main():
    print("Connecting to Telegram and syncing time...")
    # වේලාව ගැලපීමට උත්සාහ කරයි
    await app.start()
    print("Bot Started Successfully!")
    # බොට්ව දිගටම පණගන්වා තබයි
    from pyrogram import idle
    await idle()
    await app.stop()

if __name__ == "__main__":
    app.run(main())
