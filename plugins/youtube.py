from datetime import datetime, timedelta
from pyrogram import Client, filters 
from pyrogram.types import InlineKeyboardMarkup
from bot import user_time
from config import youtube_next_fetch
from helper.ytdlfunc import extractYt, create_buttons
import wget
import os
from PIL import Image

ytregex = r"^((?:https?:)?\/\/)?((?:www|m)\.)?((?:youtube\.com|youtu.be))(\/(?:[\w\-]+\?v=|embed\/|v\/)?)([\w\-]+)(\S+)?$"

@Client.on_message(filters.regex(ytregex))
async def ytdl(_, message):
    url = message.text.strip()
    title, thumbnail_url, formats = extractYt(url)
    buttons = InlineKeyboardMarkup(list(create_buttons(formats)))
    img = wget.download(thumbnail_url)
    im = Image.open(img).convert("RGB")
    thumb_path = f"{message.chat.id}.jpg"
    im.save(thumb_path, "jpeg")
    await message.reply_photo(thumb_path, caption=title, reply_markup=buttons)
