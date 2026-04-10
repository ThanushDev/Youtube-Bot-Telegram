from __future__ import unicode_literals
from pyrogram import InlineKeyboardButton
import yt_dlp as youtube_dl
from plugins.util import humanbytes
import asyncio

def buttonmap(item):
    quality = item['format']
    if "audio" in quality:
        return [InlineKeyboardButton(f"{quality} 🎵 {humanbytes(item['filesize'])}",
                                     callback_data=f"ytdata||audio||{item['format_id']}||{item['yturl']}")]
    else:
        return [InlineKeyboardButton(f"{quality} 📹 {humanbytes(item['filesize'])}",
                                     callback_data=f"ytdata||video||{item['format_id']}||{item['yturl']}")]

def create_buttons(quailitylist):
    return map(buttonmap, quailitylist)

def extractYt(yturl):
    ydl = youtube_dl.YoutubeDL()
    with ydl:
        qualityList = []
        r = ydl.extract_info(yturl, download=False)
        for format in r['formats']:
            if not "dash" in str(format['format']).lower():
                qualityList.append({
                    "format": format['format'], 
                    "filesize": format.get('filesize', 0), 
                    "format_id": format['format_id'],
                    "yturl": yturl
                })
        return r['title'], r['thumbnail'], qualityList

async def downloadvideocli(command_to_exec):
    process = await asyncio.create_subprocess_exec(*command_to_exec, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
    stdout, stderr = await process.communicate()
    t_response = stdout.decode().strip()
    filename = t_response.split("Merging formats into")[-1].split('"')[1]
    return filename

async def downloadaudiocli(command_to_exec):
    process = await asyncio.create_subprocess_exec(*command_to_exec, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
    stdout, stderr = await process.communicate()
    t_response = stdout.decode().strip()
    filename = t_response.split("Destination: ")[-1].split("\n")[0]
    return filename