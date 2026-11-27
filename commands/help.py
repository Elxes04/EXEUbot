from telethon import events
from utils.config import config, command_pattern

HELP_MESSAGE = """
✨ **EXEUbot Commands Menu** ✨

ℹ️ **System & Profile**
• `.info` - Show system, host and userbot stats
• `.dellog` - Delete the local log file
• `.backup` - Backup profile name, bio and photo
• `.revert` - Restore profile from backup

🛠️ **Utilities**
• `.ip <target>` - IP / domain RDAP lookup
• `.short <url>` - Shorten URL with TinyURL
• `.wt <city>` - Current weather information
• `.qrcode <text>` - Generate QR code image
• `.timer <N>[h|m|s] <reason>` - Set a countdown timer
• `.paste [text]` - Upload text/file to pastebin
• `.tr [lang] [text]` - Translate text via Google Translate

📥 **Media & Chat**
• `.dlyt <url>` - Download video via yt-dlp
• `.copy <username>` - Clone user profile
• `.dm <username> <message>` - Send DM to user
• `.delall` - Delete messages in chat
• `.pin [silent]` - Pin replied message
• `.unpin [all]` - Unpin replied or latest message
• `.leave` / `.kickme` - Leave group dialog
• `.silentleave` - Silently leave without notification or trace

🎭 **Fun & Encoding**
• `.hack` - Simulate hacking animation
• `.base <text>` - Base64 encode
• `.sbase <text>` - Base64 decode
• `.bin <text>` - Text to binary
• `.sbin <text>` - Binary to text

🛡️ **Whitelist**
• `.addwl <user_id|@user>` - Add user to whitelist
• `.rmwl <user_id|@user>` - Remove user from whitelist

📖 **Docs**: [Userbot Wiki](https://github.com/EXE-Official/EXEUbot/wiki/Commands)
""".strip().replace("`.", f"`{config.command_prefix}")

def register(client):
    @client.on(events.NewMessage(pattern=command_pattern(r"help"), outgoing=True))
    async def help_handler(event):
        await event.edit(HELP_MESSAGE)
