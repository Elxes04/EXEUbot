from telethon import events
from telethon.errors import ChatAdminRequiredError

async def pin_message(event, client):
    if not event.reply_to_msg_id:
        await event.edit("⚠️ Reply to a message to pin it.")
        return

    try:
        reply_msg = await event.get_reply_message()
        args = event.text.split()
        silent = len(args) > 1 and args[1].lower() == "silent"

        await client.pin_message(event.chat_id, reply_msg.id, notify=not silent)
        mode_str = " (silently)" if silent else ""
        await event.edit(f"📌 **Message pinned successfully{mode_str}!**")
    except ChatAdminRequiredError:
        await event.edit("❌ You don't have admin permissions to pin messages in this chat.")
    except Exception as e:
        await event.edit(f"❌ Error pinning message: {str(e)}")

async def unpin_message(event, client):
    try:
        args = event.text.split()
        unpin_all = len(args) > 1 and args[1].lower() == "all"

        if unpin_all:
            await client.unpin_message(event.chat_id)
            await event.edit("📌 **All pinned messages unpinned successfully!**")
        elif event.reply_to_msg_id:
            reply_msg = await event.get_reply_message()
            await client.unpin_message(event.chat_id, reply_msg.id)
            await event.edit("📌 **Message unpinned successfully!**")
        else:
            await client.unpin_message(event.chat_id)
            await event.edit("📌 **Latest pinned message unpinned successfully!**")
    except ChatAdminRequiredError:
        await event.edit("❌ You don't have admin permissions to unpin messages in this chat.")
    except Exception as e:
        await event.edit(f"❌ Error unpinning message: {str(e)}")

def register(client):
    @client.on(events.NewMessage(pattern=r'^\.pin(?:\s+(silent|loud))?$', outgoing=True))
    async def pin_handler(event):
        await pin_message(event, client)

    @client.on(events.NewMessage(pattern=r'^\.unpin(?:\s+(all))?$', outgoing=True))
    async def unpin_handler(event):
        await unpin_message(event, client)
