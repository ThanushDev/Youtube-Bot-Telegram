from pyrogram import Client, filters, StopPropagation
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

@Client.on_message(filters.command(["start"]), group=-2)
async def start(client, message):
    joinButton = InlineKeyboardMarkup([
        [InlineKeyboardButton("Github Profile", url="https://github.com/ThanushDev")],
        [InlineKeyboardButton("Bot Owner", url="https://t.me/MR_THANUWA")]
    ])
    welcomed = f"Hey <b>{message.from_user.first_name}</b>\n/help වැඩිදුර විස්තර සදහා....."
    await message.reply_text(welcomed, reply_markup=joinButton)
    raise StopPropagation
