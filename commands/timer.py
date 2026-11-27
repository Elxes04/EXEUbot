import re
import asyncio
import json
from telethon import events
from telethon.errors import FloodWaitError
from translations import translations
from utils.config import config, command_pattern

def register(client):
    @client.on(events.NewMessage(pattern=command_pattern(r"timer (\d+)([hms]) (.+)", r""), outgoing=True))
    async def timer_handler(event):
        try:
            # Parsing the command
            match = re.match(
                r'^' + re.escape(config.command_prefix) + r'timer (\d+)([hms]) (.+)',
                event.text
            )
            if not match:
                await event.reply(translations["invalid_command_format"])
                return

            time_value = int(match.group(1))
            time_unit = match.group(2)
            reason = match.group(3)

            # Convert time to seconds
            if time_unit == 'h':
                countdown_time = time_value * 3600
            elif time_unit == 'm':
                countdown_time = time_value * 60
            elif time_unit == 's':
                countdown_time = time_value
            else:
                await event.reply(translations["invalid_time_unit"])
                return

            # Initial message
            message = await event.reply(translations["timer_started"].format(reason=reason, countdown_time=countdown_time))

            # Countdown logic with adaptive interval to prevent FloodWaitError
            while countdown_time > 0:
                if countdown_time > 60:
                    step = 15
                elif countdown_time > 15:
                    step = 5
                elif countdown_time > 5:
                    step = 2
                else:
                    step = 1

                step = min(step, countdown_time)
                countdown_time -= step
                await asyncio.sleep(step)

                time_display = format_time(countdown_time)
                try:
                    await message.edit(translations["timer_running"].format(reason=reason, time_display=time_display))
                except FloodWaitError as e:
                    await asyncio.sleep(e.seconds + 1)
                except Exception:
                    pass

            # Timer finished
            try:
                await message.edit(translations["timer_finished"].format(reason=reason))
            except FloodWaitError as e:
                await asyncio.sleep(e.seconds + 1)
                await message.edit(translations["timer_finished"].format(reason=reason))

        except Exception as e:
            await event.reply(translations["error_occurred"].format(error=str(e)))
def format_time(seconds):
    """Format seconds into a more readable hh:mm:ss format."""
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    if hours > 0:
        return f"{hours}h {minutes}m {seconds}s"
    elif minutes > 0:
        return f"{minutes}m {seconds}s"
    else:
        return f"{seconds}s"
