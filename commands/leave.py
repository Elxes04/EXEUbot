from telethon import events
from translations import translations

async def leave_group(event, client, silent=False):
    try:
        if event.is_group or event.is_channel:
            chat_id = event.chat_id
            if silent:
                try:
                    await event.delete()
                except Exception:
                    pass
            else:
                await event.respond(translations.get('left_group', 'I left the group.'))

            await client.delete_dialog(chat_id)
        else:
            await event.respond(translations.get('command_groups_only', 'This command can only be used in groups.'))
    except Exception as e:
        await event.respond(translations.get('error_occurred', 'An error occurred: {error}').format(error=str(e)))

def register(client):
    @client.on(events.NewMessage(pattern=r'^\.leave$', outgoing=True))
    async def leave_handler(event):
        await leave_group(event, client, silent=False)

    @client.on(events.NewMessage(pattern=r'^\.kickme$', outgoing=True))
    async def kickme_handler(event):
        await leave_group(event, client, silent=False)

    @client.on(events.NewMessage(pattern=r'^\.silentleave$', outgoing=True))
    async def silent_leave_handler(event):
        await leave_group(event, client, silent=True)
