import os
import asyncio
import requests
from telethon import TelegramClient, events
from translations import translations
from utils.config import config, command_pattern

API_KEY = config.weather_api_key

# Function to get weather info
async def get_weather(city_name):
    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    complete_url = f"{base_url}q={city_name}&appid={API_KEY}&units=metric"
    try:
        response = await asyncio.to_thread(requests.get, complete_url, timeout=10)
    except Exception:
        return translations.get('city_not_found', 'City not found')

    if response.status_code == 200:
        data = response.json()
        main = data['main']
        wind = data['wind']
        weather_desc = data['weather'][0]['description']
        city = data['name']
        country = data['sys']['country']

        temperature = main['temp']
        pressure = main['pressure']
        humidity = main['humidity']
        wind_speed = wind['speed']

        weather_info = (
            f"{translations['weather_in']} {city}, {country}:\n\n"
            f"{translations['temperature']}: {temperature}°C\n"
            f"{translations['humidity']}: {humidity}%\n"
            f"{translations['wind_speed']}: {wind_speed} m/s\n"
            f"{translations['description']}: {weather_desc.capitalize()}\n"
            f"{translations['pressure']}: {pressure} hPa"
        )
        return weather_info
    else:
        return translations['city_not_found']

# Command to manage weather
async def weather_command(event):
    message = event.raw_text
    city_name = message[len(config.command_prefix + "wt"):].strip()

    if not city_name:
        await event.edit(translations['ask_city'])
        return

    weather_info = await get_weather(city_name)
    await event.edit(weather_info)

def register(client):
    @client.on(events.NewMessage(pattern=command_pattern(r"wt .+", r"$"), outgoing=True))
    async def handler(event):
        await weather_command(event)
