import random
import string
from typing import Dict, Optional


def generate_random_string(length: int = 10) -> str:
    """
    Генерация случайной строки из букв латинского алфавита.

    Args:
        length: Длина генерируемой строки (по умолчанию 10)

    Returns:
        str: Случайная строка
    """
    return ''.join(random.choices(string.ascii_letters, k=length))


def generate_random_email(domain: str = "test.ru") -> str:
    """
    Генерация случайного email-адреса.

    Args:
        domain: Домен для email (по умолчанию test.ru)

    Returns:
        str: Случайный email
    """
    return f"{generate_random_string(8)}@{domain}"


def generate_random_phone() -> str:
    """
    Генерация случайного номера телефона в формате +7XXXXXXXXXX.

    Returns:
        str: Случайный номер телефона
    """
    return f"+7999{''.join(random.choices(string.digits, k=7))}"


def extract_product_id(data: Dict) -> Optional[int]:
    """
    Извлечение ID первого товара из ответа API.

    Args:
        data: Словарь с ответом API (содержит поле products)

    Returns:
        Optional[int]: ID товара или None, если товары не найдены
    """
    products = data.get("products", [])
    if not products:
        return None

    first_product = products[0]
    return first_product.get("offer_id") or first_product.get("id")


def extract_order_id(data: Dict) -> Optional[str]:
    """
    Извлечение номера заказа из ответа API.

    Args:
        data: Словарь с ответом API

    Returns:
        Optional[str]: Номер заказа или None, если поле отсутствует
    """
    return data.get("order_id") or data.get("id")


def extract_product_title(data: Dict) -> Optional[str]:
    """
    Извлечение названия первого товара из ответа API.

    Args:
        data: Словарь с ответом API (содержит поле products)

    Returns:
        Optional[str]: Название товара или None, если товары не найдены
    """
    products = data.get("products", [])
    if not products:
        return None
    return products[0].get("title")


def get_product_price(data: Dict) -> Optional[float]:
    """
    Извлечение цены первого товара из ответа API.

    Args:
        data: Словарь с ответом API (содержит поле products)

    Returns:
        Optional[float]: Цена товара или None, если товары не найдены
    """
    products = data.get("products", [])
    if not products:
        return None
    return products[0].get("price")
