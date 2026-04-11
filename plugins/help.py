from pyrogram import Client, filters

@Client.on_message(Filters.command(["help"]))
async def start(client, message):
    helptxt = f"දැනට සහය දක්වන්නේ Youtube Single Video එකකට පමණි. Youtube Url එවන්න."
    await message.reply_text(helptxt)
