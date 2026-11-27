from telethon import events
from telethon.errors import ChatAdminRequiredError
from translations import translations
from utils.config import command_pattern

async def pin_message(event, client):
    if not event.reply_to_msg_id:
        await event.edit(translations['reply_to_pin'])
        return

    try:
        reply_msg = await event.get_reply_message()
        args = event.text.split()
        silent = len(args) > 1 and args[1].lower() == "silent"

        await client.pin_message(event.chat_id, reply_msg.id, notify=not silent)
        msg = translations['message_pinned_silently'] if silent else translations['message_pinned']
        await event.edit(msg)
    except ChatAdminRequiredError:
        await event.edit(translations['pin_permission_error'])
    except Exception as e:
        await event.edit(f"❌ Error pinning message: {str(e)}")

async def unpin_message(event, client):
    try:
        args = event.text.split()
        unpin_all = len(args) > 1 and args[1].lower() == "all"

        if unpin_all:
            await client.unpin_message(event.chat_id)
            await event.edit(translations['all_messages_unpinned'])
        elif event.reply_to_msg_id:
            reply_msg = await event.get_reply_message()
            await client.unpin_message(event.chat_id, reply_msg.id)
            await event.edit(translations['message_unpinned'])
        else:
            await client.unpin_message(event.chat_id)
            await event.edit(translations['latest_message_unpinned'])
    except ChatAdminRequiredError:
        await event.edit(translations['unpin_permission_error'])
    except Exception as e:
        await event.edit(f"❌ Error unpinning message: {str(e)}")

def register(client):
    @client.on(events.NewMessage(pattern=command_pattern(r"pin(?:\s+(silent|loud))?"), outgoing=True))
    async def pin_handler(event):
        await pin_message(event, client)

    @client.on(events.NewMessage(pattern=command_pattern(r"unpin(?:\s+(all))?"), outgoing=True))
    async def unpin_handler(event):
        await unpin_message(event, client)
