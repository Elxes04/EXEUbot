import asyncio
import urllib.parse
import requests
import re
from telethon import events
from utils.config import config, command_pattern
from translations import translations

async def translate_text(text: str, target_lang: str):
    def _request():
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9",
        }
        encoded = urllib.parse.quote(text)

        # Provider 1: Google clients5 (Chrome Extension translation endpoint)
        try:
            url1 = f"https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=auto&tl={target_lang}&q={encoded}"
            resp1 = requests.get(url1, headers=headers, timeout=8)
            if resp1.status_code == 200:
                data = resp1.json()
                if isinstance(data, list) and len(data) > 0:
                    if isinstance(data[0], list):
                        translated = data[0][0]
                        src = data[0][1] if len(data[0]) > 1 else "auto"
                        return translated, src
                    elif isinstance(data[0], str):
                        return data[0], "auto"
        except Exception:
            pass

        # Provider 2: Google translate_a/single
        try:
            url2 = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl={target_lang}&dt=t&q={encoded}"
            resp2 = requests.get(url2, headers=headers, timeout=8)
            if resp2.status_code == 200:
                data = resp2.json()
                translated_parts = [part[0] for part in data[0] if part and part[0]]
                src = data[2] if len(data) > 2 else "auto"
                return "".join(translated_parts), src
        except Exception:
            pass

        # Provider 3: MyMemory Translation API fallback
        try:
            url3 = f"https://api.mymemory.translated.net/get?q={encoded}&langpair=Autodetect|{target_lang}"
            resp3 = requests.get(url3, headers=headers, timeout=8)
            if resp3.status_code == 200:
                data = resp3.json()
                matches = data.get("matches", [])
                src = "auto"
                if matches and isinstance(matches, list) and "source" in matches[0]:
                    src = matches[0]["source"].split("-")[0]
                return data["responseData"]["translatedText"], src
        except Exception as e:
            raise RuntimeError(f"All translation providers failed: {e}")

        raise RuntimeError("Translation rate-limited across all providers.")

    return await asyncio.to_thread(_request)

async def handle_translate(event, client):
    raw = event.text.strip()
    match = re.match(
        r'^' + re.escape(config.command_prefix) + r'tr(?:\s+([a-zA-Z]{2,5}))?(?:\s+([\s\S]+))?$',
        raw
    )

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
        await event.edit(translations['tr_usage'])
        return

    await event.edit(translations['tr_translating'])

    try:
        translated, src = await translate_text(content, target_lang)
        await event.edit(translations['tr_header'].format(src=src.upper(), target=target_lang.upper(), translated=translated))
    except Exception as e:
        await event.edit(translations['tr_failed'].format(error=str(e)))

def register(client):
    @client.on(events.NewMessage(pattern=command_pattern(r"tr(?:\s+[\s\S]+)?"), outgoing=True))
    async def handler(event):
        await handle_translate(event, client)
