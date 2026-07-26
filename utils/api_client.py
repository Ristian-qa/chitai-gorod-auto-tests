import requests
from typing import Optional, Dict, List
from config import Config


class APIClient:
    """Клиент для работы с API Читай-город."""

    def __init__(
        self,
        base_url: str,
        cookies: Optional[List[Dict]] = None
    ):
        self.base_url = base_url
        self.session = requests.Session()

        # Заголовки
        self.session.headers.update({
            "Origin": "https://chitai-gorod.ru",
            "Referer": "https://chitai-gorod.ru/",
            "Content-Type": "application/json",
            "Accept": "*/*",
            "User-Agent": "PostmanRuntime/7.55.1",
            "Cookie": "__ddg1_=mGNX0hmki6Rxe1CRmO5j"  # ← Кука в заголовках!
        })

        if Config.ACCESS_TOKEN:
            self.session.headers.update({
                "Authorization": f"Bearer {Config.ACCESS_TOKEN}"
            })
            print("✅ Токен добавлен в заголовки")
        else:
            print("❌ Токен НЕ найден")

        # Добавляем куки, если они переданы
        if cookies:
            for cookie in cookies:
                if cookie.get("name") != "__ddg1_":
                    self.session.cookies.set(
                        cookie.get("name"),
                        cookie.get("value")
                    )

        print("✅ APIClient настроен")

    def _request(
        self,
        method: str,
        endpoint: str,
        **kwargs
    ) -> requests.Response:
        url = self.base_url + endpoint
        print(f"📤 {method} {url}")
        return self.session.request(method, url, **kwargs)

    def get(
        self,
        endpoint: str,
        params: Optional[Dict] = None
    ) -> requests.Response:
        return self._request("GET", endpoint, params=params)

    def post(
        self,
        endpoint: str,
        data: Optional[Dict] = None,
        json_data: Optional[Dict] = None
    ) -> requests.Response:
        return self._request("POST", endpoint, data=data, json=json_data)

    def put(
        self,
        endpoint: str,
        data: Optional[Dict] = None
    ) -> requests.Response:
        return self._request("PUT", endpoint, json=data)

    def delete(self, endpoint: str) -> requests.Response:
        return self._request("DELETE", endpoint)

    # 1. ПОИСК

    def search_books(
        self,
        query: str,
        city_id: int = 11116,
        page: int = 1,
        per_page: int = 60
    ) -> requests.Response:
        params = {
            "phrase": query,
            "customerCityId": str(city_id),
            "products[page]": str(page),
            "products[per-page]": str(per_page),
            "include": "accentCard"
        }
        print(f"📋 Параметры: {params}")
        return self.get("/web/api/v2/search/product", params=params)

    # 2. КОРЗИНА

    def add_to_cart(
        self,
        offer_id: int,
        quantity: int = 1
    ) -> requests.Response:
        data = {"offerId": offer_id, "quantity": quantity}
        return self.post("/web/api/v1/cart/product", json_data=data)

    def get_cart(self) -> requests.Response:
        return self.get("/web/api/v1/cart")

    def delete_from_cart(self, offer_id: int) -> requests.Response:
        return self.delete(f"/web/api/v1/cart/product/{offer_id}")

    def clear_cart(self) -> requests.Response:
        return self.delete("/web/api/v1/cart")

    # 3. ОФОРМЛЕНИЕ ЗАКАЗА

    def checkout_order(
        self,
        city_id: int = 11116,
        shipment_id: int = 34,
        shipment_point_id: int = 16641,
        shipment_type: str = "pickup",
        user_type: str = "individual",
        order_type: str = "order"
    ) -> requests.Response:
        params = {
            "cityID": city_id,
            "shipmentID": shipment_id,
            "shipmentPointID": shipment_point_id,
            "shipmentType": shipment_type,
            "userType": user_type,
            "orderType": order_type
        }
        return self.get("/web/api/v1/orders/checkout", params=params)

    def create_order(self, order_data: Dict) -> requests.Response:
        return self.post("/web/api/v2/order/create", json_data=order_data)

    def get_orders(
        self,
        page: int = 1,
        per_page: int = 16,
        sort: str = "latest"
    ) -> requests.Response:
        params = {"page": page, "perPage": per_page, "sort": sort}
        return self.get("/web/api/v2/orders", params=params)

    def get_order_by_id(self, order_id: int) -> requests.Response:
        return self.get(f"/web/api/v2/orders/{order_id}")

    # 4. ДОСТАВКА

    def get_delivery_types(self) -> requests.Response:
        return self.get("/web/api/v1/delivery/available-types")
