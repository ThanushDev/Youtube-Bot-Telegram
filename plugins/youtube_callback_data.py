import asyncio
import os
from pyrogram import Client, InlineKeyboardButton
from pyrogram.types import InlineKeyboardMarkup, InputMediaVideo, InputMediaDocument
from helper.ffmfunc import duration
from helper.ytdlfunc import downloadvideocli, downloadaudiocli

@Client.on_callback_query()
async def catch_youtube_fmtid(c, m):
    cb_data = m.data
    if cb_data.startswith("ytdata||"):
        yturl = cb_data.split("||")[-1]
        format_id = cb_data.split("||")[-2]
        media_type = cb_data.split("||")[-3]
        
        if media_type == 'video':
            filename = await downloadvideocli(["yt-dlp", "-f", f"{format_id}+bestaudio", "--merge-output-format", "mp4", yturl])
            await c.send_video(m.message.chat.id, video=filename, caption=os.path.basename(filename))
