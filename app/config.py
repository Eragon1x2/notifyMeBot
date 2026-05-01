import os
from zoneinfo import ZoneInfo

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
APP_TIMEZONE_NAME = os.getenv("APP_TIMEZONE", "Europe/Bucharest")
APP_TIMEZONE = ZoneInfo(APP_TIMEZONE_NAME)

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is not set in .env file")
