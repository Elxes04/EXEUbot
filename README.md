![banner](assets/banner.jpeg)

<a href="https://polar.sh/EXE-Official/EXEUbot"><img src="https://polar.sh/embed/seeks-funding-shield.svg?org=EXE-Official&repo=EXEUbot" alt="Seek Funding Shield"/></a>
![GitHub Repo stars](https://img.shields.io/github/stars/EXE-Official/EXEUbot)
![GitHub Downloads (all assets, all releases)](https://img.shields.io/github/downloads/EXE-Official/EXEUbot/total)
![GitHub forks](https://img.shields.io/github/forks/EXE-Official/EXEUbot)
![GitHub contributors](https://img.shields.io/github/contributors/EXE-Official/EXEUbot)
![GitHub License](https://img.shields.io/github/license/EXE-Official/EXEUbot)

# EXEUbot

A free and open-source Telegram userbot based on Telethon and fully modular.

## ⚠️ Warnings

> [!CAUTION]
> USE OF USERBOT ON TELEGRAM IS PROHIBITED AND MAY RESULT IN THE BANNING OF YOUR ACCOUNT. WE DO NOT ASSUME ANY RESPONSIBILITY. THIS PROJECT IS FOR EDUCATIONAL PURPOSES ONLY.

> [!CAUTION]
> IF YOU DO NOT HAVE CODING EXPERIENCE, WE DO NOT RECOMMEND PROCEEDING. USING THIS USERBOT REQUIRES SOME KNOWLEDGE OF PYTHON AND THE TELETHON LIBRARY. CONTINUE AT YOUR OWN RISK.

## Installation & Configuration

See the [Wiki](https://github.com/EXE-Official/EXEUbot/wiki/Installation) for general installation instructions.

### Quick Setup with Nix (Recommended)

If you use Nix or NixOS, development environments are provided out of the box with Python 3.11, Poetry, FFmpeg, and native build dependencies:

```bash
# Classic Nix
nix-shell

# Nix Flakes
nix develop
```

Once in the shell:
```bash
poetry install
cp config.ini.example config.ini  # Fill in your api_id and api_hash
poetry run python main.py
```

### Environment Variables & Downloader Options

EXEUbot supports standard `.ini` configuration as well as modern environment variables (great for Docker, Nix, and systemd):
- `TELEGRAM_API_ID` & `TELEGRAM_API_HASH`: Telegram API credentials from https://my.telegram.org
- `LOG_LEVEL`: Logging verbosity (`debug`, `info`, `warn`, `error`)
- `BOT_LANG` or `LANG_BOT`: Userbot interface language (e.g. `en`, `it`, `de`, `es`, `fr`, `ru`, `uk`, `pl`)
- `WHITELIST_ENABLED` & `WHITELIST_LIMIT`: Spam protection settings
- `OPENWEATHER_API_KEY`: OpenWeatherMap API key for `.wt`
- `DOWNLOADER_CONVERT_TO_MP4`: Set `True` to convert/remux downloaded media to MP4 for Telegram native streaming, or `False` to send as-is (e.g. WebM)
- `DOWNLOADER_MAX_RESOLUTION`: Maximum resolution height in pixels (e.g. `1080`, `720`)
- `DOWNLOADER_KEEP_DOWNLOADED`: Set `True` to keep files in `downloads/` or `False` to delete after sending

Type `.help` in any chat to view the interactive commands menu!


## Features

- Fully modular and customizable
- Multi-language support
- Easy to install and configure
- Based on the powerful Telethon library
- Regular updates and active community support

## Translation Status

[![Translation Status](https://hosted.weblate.org/widget/exeubot/translations/multi-blue.svg)](https://hosted.weblate.org/engage/exeubot/)

We need your help to translate EXEUbot into different languages! If you are fluent in a language other than English, please consider contributing to our translation efforts. Visit our [Weblate page](https://hosted.weblate.org/engage/exeubot/) to get started.

## Roadmap

- [ ] Plugins repository (coming soon)
- [ ] Ability to enable/disable a module from the config.ini file
- [ ] Ability to change commands prefix in config.ini file

## Contributing

We welcome contributions from the community! If you would like to contribute, please check out our [Contributing Guidelines](https://github.com/EXE-Official/EXEUbot/blob/main/CONTRIBUTING.md) and [Code of Conduct](https://github.com/EXE-Official/EXEUbot/blob/main/CODE_OF_CONDUCT.md).

## Donate & Star

> [!NOTE]
> This software is completely free and open-source. If you find it valuable, please consider making a donation and to star the repo to support our work.

[![Star History Chart](https://api.star-history.com/svg?repos=EXE-Official/EXEUbot&type=Date)](https://star-history.com/#EXE-Official/EXEUbot&Date)

<a href="https://polar.sh/EXE-Official"><picture><source media="(prefers-color-scheme: dark)" srcset="https://polar.sh/embed/subscribe.svg?org=EXE-Official&label=Subscribe&darkmode"><img alt="Subscribe on Polar" src="https://polar.sh/embed/subscribe.svg?org=EXE-Official&label=Subscribe"></picture></a>
