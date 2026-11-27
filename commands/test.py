from telethon import TelegramClient, events
from utils.config import command_pattern

async def test_command(event):
    await event.edit("Online!")

def register(client):
    @client.on(events.NewMessage(pattern=command_pattern(r"test"), outgoing=True))
    async def handler(event):
        await test_command(event)