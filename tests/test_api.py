import json
import subprocess
import pytest
import urllib.parse
from utils.token_loader import get_token

# Базовый URL API
BASE_URL = "https://web-agr.chitai-gorod.ru"


def run_curl(url: str, token: str, extra_headers: list = None,
             data: str = None) -> dict:
    """
    Выполняет curl-запрос и возвращает результат.

    Args:
        url: URL запроса
        token: Bearer-токен
        extra_headers: Дополнительные заголовки (list of strings)
        data: Тело запроса (для POST)

    Returns:
        dict: Распарсенный JSON-ответ
    """
    headers = [
        "--header 'Origin: https://chitai-gorod.ru'",
        "--header 'Referer: https://chitai-gorod.ru/'",
        f"--header 'Authorization: Bearer {token}'",
        "--header 'Cookie: __ddg1_=mGNX0hmki6Rxe1CRmO5j'",
    ]

    if extra_headers:
        headers.extend(extra_headers)

    header_str = " ".join(headers)
    data_str = f"--data '{data}'" if data else ""

    cmd = "curl --location '{url}' {header_str} {data_str}".format(
        url=url,
        header_str=header_str,
        data_str=data_str
    )

    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    assert result.returncode == 0, f"cURL не выполнился: {result.stderr}"

    return json.loads(result.stdout)


def search_url(query: str, city_id: int = 11116) -> str:
    """Формирует URL для поиска."""
    encoded = urllib.parse.quote(query)
    return (
        f"{BASE_URL}/web/api/v2/search/product"
        f"?phrase={encoded}&customerCityId={city_id}"
    )


CART_URL = f"{BASE_URL}/web/api/v1/cart/product"


@pytest.mark.api
class TestSearchAPI:
    """API-тесты для функции поиска товара."""

    @pytest.mark.positive
    def test_search_by_title(self):
        """Поиск товара по названию."""
        token = get_token()
        url = search_url("Война")
        data = run_curl(url, token)
        assert "data" in data, "Нет поля data в ответе"

    @pytest.mark.negative
    def test_search_empty_query(self):
        """Поиск с пустым запросом."""
        token = get_token()
        url = search_url("")
        data = run_curl(url, token)
        assert "errors" in data, "Ожидалась ошибка валидации"

    @pytest.mark.negative
    def test_search_long_query(self):
        """Поиск с очень длинным запросом."""
        token = get_token()
        long_query = "а" * 256
        url = search_url(long_query)
        data = run_curl(url, token)
        assert "errors" in data, "Ожидалась ошибка валидации"


@pytest.mark.api
class TestCartAPI:
    """API-тесты для функции добавления товара в корзину."""

    @pytest.mark.positive
    def test_add_to_cart(self):
        """Добавление товара в корзину."""
        token = get_token()

        # 1. Ищем товар
        url = search_url("Война")
        search_data = run_curl(url, token)

        products = (
            search_data.get("data", {})
            .get("relationships", {})
            .get("products", {})
            .get("data", [])
        )
        assert len(products) > 0, "Товары не найдены"

        offer_id = int(products[0].get("id"))
        assert offer_id, "Не найден offer_id"

        # 2. Добавляем в корзину
        data = f'{{"offerId": {offer_id}, "quantity": 1}}'
        result_data = run_curl(
            CART_URL,
            token,
            extra_headers=["--header 'Content-Type: application/json'"],
            data=data
        )

        assert result_data, "Ответ от сервера пустой"

    @pytest.mark.negative
    def test_add_to_cart_invalid_offer(self):
        """Добавление несуществующего товара."""
        token = get_token()
        data = '{"offerId": 999999999, "quantity": 1}'
        result_data = run_curl(
            CART_URL,
            token,
            extra_headers=["--header 'Content-Type: application/json'"],
            data=data
        )

        error_msg = result_data.get("errors", [])
        assert error_msg, "Ожидалась ошибка валидации"
