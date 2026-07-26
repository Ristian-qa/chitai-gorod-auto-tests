import os
from dotenv import load_dotenv

load_dotenv()


def get_token() -> str:
    """Возвращает ACCESS_TOKEN из переменных окружения."""
    token = os.getenv("ACCESS_TOKEN")
    if not token:
        raise ValueError("ACCESS_TOKEN не найден в .env файле")
    return token
