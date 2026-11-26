import json
import os
from utils.config import config

def load_language():
    return config.language

def load_translations(lang):
    translations_folder = os.path.join(os.path.dirname(__file__), 'translations')
    translations_file = os.path.join(translations_folder, f'{lang}.json')
    
    if not os.path.exists(translations_file):
        # Fall back to English if specified translation file does not exist
        fallback_file = os.path.join(translations_folder, 'en.json')
        if os.path.exists(fallback_file):
            translations_file = fallback_file
        else:
            raise FileNotFoundError(f"No translation file found for language: {lang}")
    
    with open(translations_file, 'r', encoding='utf-8') as f:
        translations = json.load(f)
    
    return translations

def get_translations():
    lang = load_language()
    return load_translations(lang)

translations = get_translations()
