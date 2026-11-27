import os
import configparser
import re
from pathlib import Path
from typing import Optional

BASE_DIR = Path(__file__).resolve().parent.parent

class Config:
    def __init__(self, config_file: Optional[str] = None):
        self.config_path = Path(config_file) if config_file else (BASE_DIR / "config.ini")
        self.parser = configparser.ConfigParser()
        if self.config_path.exists():
            self.parser.read(self.config_path, encoding='utf-8')

    @property
    def api_id(self) -> int:
        val = os.getenv("TELEGRAM_API_ID") or self.parser.get('telegram', 'api_id', fallback="0")
        try:
            return int(val)
        except (ValueError, TypeError):
            return 0

    @property
    def api_hash(self) -> str:
        return os.getenv("TELEGRAM_API_HASH") or self.parser.get('telegram', 'api_hash', fallback="")

    @property
    def log_level(self) -> str:
        return os.getenv("LOG_LEVEL") or self.parser.get('var', 'log_level', fallback="info")

    @property
    def command_prefix(self) -> str:
        prefix = os.getenv("COMMAND_PREFIX") or os.getenv("PREFIX") or self.parser.get('var', 'prefix', fallback=".")
        prefix = prefix.strip()
        return prefix or "."

    @property
    def backup_dir(self) -> str:
        val = os.getenv("BACKUP_DIR") or self.parser.get('var', 'backup_dir', fallback="backup")
        p = Path(val)
        abs_path = p if p.is_absolute() else BASE_DIR / p
        os.makedirs(abs_path, exist_ok=True)
        return str(abs_path)

    @property
    def language(self) -> str:
        return os.getenv("LANG_BOT") or os.getenv("BOT_LANG") or self.parser.get('language', 'lang', fallback="en")

    @property
    def whitelist_enabled(self) -> bool:
        env = os.getenv("WHITELIST_ENABLED")
        if env is not None:
            return env.lower() in ("true", "1", "yes")
        return self.parser.getboolean('whitelist', 'enabled', fallback=True)

    @property
    def whitelist_message_limit(self) -> int:
        env = os.getenv("WHITELIST_LIMIT")
        if env is not None:
            try:
                return int(env)
            except ValueError:
                pass
        return self.parser.getint('whitelist', 'message_limit', fallback=3)

    @property
    def weather_api_key(self) -> str:
        return os.getenv("OPENWEATHER_API_KEY") or self.parser.get('plugins', 'OpenWeatherMapKey', fallback="")

    @property
    def downloader_convert_to_mp4(self) -> bool:
        env = os.getenv("DOWNLOADER_CONVERT_TO_MP4")
        if env is not None:
            return env.lower() in ("true", "1", "yes")
        return self.parser.getboolean('downloader', 'convert_to_mp4', fallback=True)

    @property
    def downloader_max_resolution(self) -> int:
        env = os.getenv("DOWNLOADER_MAX_RESOLUTION")
        if env is not None:
            try:
                return int(env)
            except ValueError:
                pass
        return self.parser.getint('downloader', 'max_resolution', fallback=1080)

    @property
    def downloader_keep_downloaded(self) -> bool:
        env = os.getenv("DOWNLOADER_KEEP_DOWNLOADED")
        if env is not None:
            return env.lower() in ("true", "1", "yes")
        return self.parser.getboolean('downloader', 'keep_downloaded', fallback=False)

    @property
    def downloader_dir(self) -> str:
        val = os.getenv("DOWNLOADS_DIR") or self.parser.get('downloader', 'downloads_dir', fallback="downloads")
        p = Path(val)
        abs_path = p if p.is_absolute() else BASE_DIR / p
        os.makedirs(abs_path, exist_ok=True)
        return str(abs_path)

config = Config()


def command_pattern(command: str, suffix: str = r"$") -> str:
    prefix = re.escape(config.command_prefix)
    return rf"^{prefix}{command}{suffix}"
