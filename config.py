import os
import json
from dotenv import load_dotenv

load_dotenv()


class Config:
    BASE_URL = os.getenv("BASE_URL", "https://chitai-gorod.ru")
    API_URL = os.getenv("API_URL", "https://web-agr.chitai-gorod.ru")
    TEST_PHONE = os.getenv("TEST_PHONE", "")

    # 🔑 Живой Bearer-токен
    ACCESS_TOKEN = os.getenv("ACCESS_TOKEN", "")
    print(f"🔑 ACCESS_TOKEN загружен: {
        ACCESS_TOKEN[:30] if ACCESS_TOKEN else 'ПУСТО'}...")  # ВРЕМЕННО

    COOKIES_JSON = os.getenv("COOKIES_JSON", "[]")

    @classmethod
    def get_cookies(cls) -> list:
        try:
            return json.loads(cls.COOKIES_JSON)
        except json.JSONDecodeError:
            return []

    HEADLESS_MODE = os.getenv("HEADLESS_MODE", "false").lower() == "true"
    DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", 10))
    IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", 5))
    PAGE_LOAD_TIMEOUT = int(os.getenv("PAGE_LOAD_TIMEOUT", 30))
    ALLURE_RESULTS_DIR = "allure-results"


print(f"🔑 Config.ACCESS_TOKEN = {
    Config.ACCESS_TOKEN[:30] if Config.ACCESS_TOKEN else 'ПУСТО'}...")
