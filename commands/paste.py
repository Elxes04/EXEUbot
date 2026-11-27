import asyncio
import requests
from telethon import events
from translations import translations
from utils.config import command_pattern

async def create_paste(content: str) -> str:
    def _upload():
        resp = requests.post(
            "https://dpaste.org/api/",
            data={
                "content": content,
                "format": "url",
                "expiry_days": 14,
            },
            timeout=15
        )
        resp.raise_for_status()
        return resp.text.strip()

    return await asyncio.to_thread(_upload)

async def paste_handler(event, client):
    content = ""

    # Check for inline text
    parts = event.text.split(maxsplit=1)
    if len(parts) > 1:
        content = parts[1].strip()

    # If no inline text, check if replied to a message
    if not content and event.reply_to_msg_id:
        reply = await event.get_reply_message()
        if reply:
            if reply.raw_text:
                content = reply.raw_text
            elif reply.media and reply.file and reply.file.size and reply.file.size < 1024 * 1024:
                # Small text document/file
                data = await reply.download_media(bytes)
                if data:
                    try:
                        content = data.decode('utf-8')
                    except UnicodeDecodeError:
                        content = data.decode('latin-1', errors='replace')

    if not content:
        await event.edit(translations['paste_no_text'])
        return

    await event.edit(translations['paste_uploading'])

    try:
        url = await create_paste(content)
        await event.edit(translations['paste_success'].format(url=url))
    except Exception as e:
        await event.edit(translations['paste_error'].format(error=str(e)))

def register(client):
    @client.on(events.NewMessage(pattern=command_pattern(r"paste(?:\s+[\s\S]+)?"), outgoing=True))
    async def handler(event):
        await paste_handler(event, client)
