import asyncio
from telethon.errors import FloodWaitError

async def loading_animation(event, message, duration=5, interval=1.0):
    animation_chars = ["⠋", "⠙", "⠹", "⠽", "⠿", "⠃"]
    end_time = asyncio.get_event_loop().time() + duration
    char_index = 0
    while asyncio.get_event_loop().time() < end_time:
        char = animation_chars[char_index % len(animation_chars)]
        char_index += 1
        try:
            await event.edit(f"{char} {message}")
            await asyncio.sleep(interval)
        except FloodWaitError as e:
            await asyncio.sleep(e.seconds)
            break
        except Exception:
            break
