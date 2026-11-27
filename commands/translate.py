import asyncio
import urllib.parse
import requests
import re
from telethon import events
from utils.config import config

async def translate_text(text: str, target_lang: str):
    def _request():
        encoded = urllib.parse.quote(text)
        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl={target_lang}&dt=t&q={encoded}"
        resp = requests.get(url, timeout=12)
        resp.raise_for_status()
        data = resp.json()
        translated_parts = [part[0] for part in data[0] if part[0]]
        translated_str = "".join(translated_parts)
        src_lang = data[2] if len(data) > 2 else "auto"
        return translated_str, src_lang

    return await asyncio.to_thread(_request)

async def handle_translate(event, client):
    raw = event.text.strip()
    match = re.match(r'^\.tr(?:\s+([a-zA-Z]{2,5}))?(?:\s+([\s\S]+))?$', raw)

    first_arg = match.group(1) if match else None
    rest_text = match.group(2) if match else None

    target_lang = config.language or "en"
    content = ""

    # Known common 2-character / 3-character language codes
    if first_arg:
        if len(first_arg) in (2, 3) or first_arg.lower() in ("zh-cn", "zh-tw"):
            target_lang = first_arg.lower()
            content = rest_text or ""
        else:
            # First arg was actually the start of text
            content = (first_arg + (" " + rest_text if rest_text else "")).strip()

    # If no inline text, check replied message
    if not content and event.reply_to_msg_id:
        reply = await event.get_reply_message()
        if reply and reply.raw_text:
            content = reply.raw_text

    if not content:
        await event.edit("⚠️ Please provide text or reply to a message to translate.\n\nUsage: `.tr [lang_code] [text]`")
        return

    await event.edit("🌐 **Translating...**")

    try:
        translated, src = await translate_text(content, target_lang)
        await event.edit(
            f"🌐 **Translation ({src.upper()} ➔ {target_lang.upper()})**\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"{translated}"
        )
    except Exception as e:
        await event.edit(f"❌ Translation failed: {str(e)}")

def register(client):
    @client.on(events.NewMessage(pattern=r'^\.tr(?:\s+[\s\S]+)?$', outgoing=True))
    async def handler(event):
        await handle_translate(event, client)
