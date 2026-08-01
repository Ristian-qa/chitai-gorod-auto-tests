from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Класс для страницы оформления заказа."""

    # === ЛОКАТОРЫ ===
    PHONE_INPUT = (By.CSS_SELECTOR, "input[name='phone']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[name='first_name']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[name='last_name']")
    DELIVERY_PICKUP = (By.CSS_SELECTOR, "label:has(input[value='pickup'])")
    DELIVERY_COURIER = (By.CSS_SELECTOR, "label:has(input[value='courier'])")
    PICKUP_POINT_SELECT = (By.CSS_SELECTOR, ".pickup-point-select")
    PICKUP_POINT_LIST = (By.CSS_SELECTOR, ".pickup-point-list .pickup-item")
    PAYMENT_CARD_ONLINE = (
        By.CSS_SELECTOR, "label:has(input[value='card_online'])")
    PAYMENT_CASH = (By.CSS_SELECTOR, "label:has(input[value='cash'])")
    PAYMENT_CARD_OFFLINE = (
        By.CSS_SELECTOR, "label:has(input[value='card_offline'])")
    ORDER_BUTTON = (
        By.CSS_SELECTOR, "[data-testid-button-cart='goToCheckout']")
    ORDER_CONFIRMATION = (By.CSS_SELECTOR, ".order-confirmation")
    ORDER_ID = (By.CSS_SELECTOR, ".order-number")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message")
    FIELD_ERROR = (By.CSS_SELECTOR, ".field-error")
    BONUS_CHECKBOX = (By.CSS_SELECTOR, "input[name='use_bonuses']")
    BONUS_AVAILABLE = (By.CSS_SELECTOR, ".bonus-available")
    TOTAL_PRICE = (By.CSS_SELECTOR, ".total-price")
    ORDER_SUCCESS_TITLE = (By.CSS_SELECTOR, ".success-title")

    # === ЛОКАТОРЫ ДЛЯ СТРАНИЦЫ ОФОРМЛЕНИЯ ===
    CHECKOUT_PAGE_TITLE = (
        By.CSS_SELECTOR, ".checkout-page__title, .order-page__title")
    CHECKOUT_FORM = (By.CSS_SELECTOR, "form, .checkout-form")

    def fill_phone(self, phone: str) -> None:
        """Заполнение поля телефона."""
        self.input_text(self.PHONE_INPUT, phone)

    def fill_email(self, email: str) -> None:
        """Заполнение поля email."""
        self.input_text(self.EMAIL_INPUT, email)

    def fill_first_name(self, first_name: str) -> None:
        """Заполнение поля имени."""
        self.input_text(self.FIRST_NAME_INPUT, first_name)

    def fill_last_name(self, last_name: str) -> None:
        """Заполнение поля фамилии."""
        self.input_text(self.LAST_NAME_INPUT, last_name)

    def fill_customer_data(
        self,
        phone: str,
        email: str,
        first_name: str = "Тест",
        last_name: str = "Тестов"
    ) -> None:
        """Заполнение всех контактных данных."""
        self.fill_phone(phone)
        self.fill_email(email)
        self.fill_first_name(first_name)
        self.fill_last_name(last_name)

    def select_delivery_pickup(self) -> None:
        """Выбор самовывоза."""
        self.click(self.DELIVERY_PICKUP)

    def select_delivery_courier(self) -> None:
        """Выбор курьерской доставки."""
        self.click(self.DELIVERY_COURIER)

    def select_pickup_point(self, index: int = 0) -> None:
        """Выбор пункта выдачи по индексу."""
        self.click(self.PICKUP_POINT_SELECT)
        points = self.find_elements(self.PICKUP_POINT_LIST)
        if points and index < len(points):
            points[index].click()

    def select_payment_card_online(self) -> None:
        """Выбор оплаты картой онлайн."""
        self.click(self.PAYMENT_CARD_ONLINE)

    def select_payment_card_offline(self) -> None:
        """Выбор оплаты картой при получении."""
        self.click(self.PAYMENT_CARD_OFFLINE)

    def select_payment_cash(self) -> None:
        """Выбор оплаты наличными."""
        self.click(self.PAYMENT_CASH)

    def use_bonuses(self) -> None:
        """Применение бонусов."""
        self.click(self.BONUS_CHECKBOX)

    def submit_order(self) -> None:
        """Оформление заказа."""
        self.click(self.ORDER_BUTTON)

    def is_order_confirmed(self) -> bool:
        """Проверка, что заказ оформлен."""
        return self.is_element_present(self.ORDER_CONFIRMATION)

    def is_order_success(self) -> bool:
        """Проверка сообщения об успехе."""
        return self.is_element_present(self.ORDER_SUCCESS_TITLE)

    def get_order_id(self) -> str:
        """Получение номера заказа."""
        return self.get_text(self.ORDER_ID)

    def is_field_error_visible(self) -> bool:
        """Проверка наличия ошибки валидации."""
        return self.is_element_present(self.FIELD_ERROR)

    def is_auth_form_visible(self) -> bool:
        """Проверка, появилась ли форма авторизации."""
        return self.is_element_present(self.AUTH_FORM, timeout=3)

    def is_order_button_clickable(self) -> bool:
        """
        Проверка, что кнопка 'Оформить заказ' кликабельна.
        Возвращает True, если кнопка доступна для клика.
        """
        try:
            self.wait.until(EC.element_to_be_clickable(self.ORDER_BUTTON))
            return True
        except Exception:
            return False

    def is_on_checkout_page(self) -> bool:
        """
        Проверка, что мы на странице оформления заказа.
        Проверяем наличие формы или заголовка страницы.
        """
        # Проверяем наличие формы оформления
        if self.is_element_present(self.CHECKOUT_FORM, timeout=3):
            return True
        # Или наличие заголовка страницы
        if self.is_element_present(self.CHECKOUT_PAGE_TITLE, timeout=3):
            return True
        # Или наличие поля телефона
        if self.is_element_present(self.PHONE_INPUT, timeout=3):
            return True
        return False
