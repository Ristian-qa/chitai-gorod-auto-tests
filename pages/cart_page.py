from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time


class CartPage(BasePage):
    """Класс для страницы корзины."""

    # === ЛОКАТОРЫ ===
    CART_ICON = (By.CSS_SELECTOR, "[data-testid-button-header='cart']")
    CART_COUNT = (
        By.CSS_SELECTOR, "[data-testid-indicator-header='cartCounter']")
    CHECKOUT_BUTTON = (
        By.CSS_SELECTOR, "[data-testid-button-cart='goToCheckout']")
    CART_ITEM_DELETE = (
        By.CSS_SELECTOR, "[data-testid-button-cart='removeProduct']")

    # === КНОПКИ ИЗМЕНЕНИЯ КОЛИЧЕСТВА ===
    QUANTITY_PLUS = (By.CSS_SELECTOR, "[data-testid-button-cart='increment']")
    QUANTITY_MINUS = (By.CSS_SELECTOR, "[data-testid-button-cart='decrement']")

    # === ЛОКАТОРЫ ДЛЯ ТОВАРОВ В КОРЗИНЕ ===
    CART_ITEMS = (By.CSS_SELECTOR, ".cart-item")
    CART_ITEM_TITLE = (By.CSS_SELECTOR, ".cart-item .title")
    CART_ITEM_PRICE = (By.CSS_SELECTOR, "[data-testid-text-cart-item='price']")
    CART_ITEM_QUANTITY = (
        By.CSS_SELECTOR, "[data-testid-input-cart='quantity']")
    CART_TOTAL_PRICE = (By.CSS_SELECTOR, "[data-testid-text-cart-sidebar]")
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, ".empty-cart")
    ITEM_REMOVED_MESSAGE = (By.CSS_SELECTOR, ".cart-item-deleted__title")

    def get_cart_count(self) -> int:
        try:
            text = self.get_text(self.CART_COUNT)
            return int(text)
        except (ValueError, AttributeError):
            return 0

    def open_cart(self) -> None:
        self.click(self.CART_ICON)

    def get_cart_items_count(self) -> int:
        items = self.find_elements(self.CART_ITEMS)
        return len(items)

    def get_item_title(self, index: int = 0) -> str:
        items = self.find_elements(self.CART_ITEM_TITLE)
        return items[index].text if items else ""

    def get_item_price(self, index: int = 0) -> str:
        items = self.find_elements(self.CART_ITEM_PRICE)
        return items[index].text if items else ""

    def get_item_quantity(self, index: int = 0) -> int:
        quantities = self.find_elements(self.CART_ITEM_QUANTITY)
        if quantities:
            value = quantities[index].get_attribute("value")
            return int(value) if value else 0
        return 0

    def change_quantity(self, quantity: int, index: int = 0) -> None:
        """
        Изменение количества товара с помощью кнопок + и -.

        Args:
            quantity: Новое количество
            index: Индекс товара (по умолчанию 0)
        """
        current_qty = self.get_item_quantity(index)

        if current_qty < quantity:
            diff = quantity - current_qty
            for _ in range(diff):
                plus_btn = self.find_element(self.QUANTITY_PLUS)
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});",
                    plus_btn
                )
                time.sleep(0.3)
                plus_btn.click()
                time.sleep(0.5)
        elif current_qty > quantity:
            diff = current_qty - quantity
            for _ in range(diff):
                minus_btn = self.find_element(self.QUANTITY_MINUS)
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});",
                    minus_btn
                )
                time.sleep(0.3)
                minus_btn.click()
                time.sleep(0.5)

    def get_total_price(self) -> str:
        return self.get_text(self.CART_TOTAL_PRICE)

    def delete_item(self, index: int = 0) -> None:
        delete_btns = self.find_elements(self.CART_ITEM_DELETE)
        if delete_btns and index < len(delete_btns):
            delete_btns[index].click()
            time.sleep(1)

    def go_to_checkout(self) -> None:
        self.click(self.CHECKOUT_BUTTON)

    def is_cart_empty(self) -> bool:
        if self.is_element_present(self.EMPTY_CART_MESSAGE):
            return True
        items = self.find_elements(self.CART_ITEMS)
        return len(items) == 0

    def is_delete_button_present(self) -> bool:
        return self.is_element_present(self.CART_ITEM_DELETE)

    def is_item_removed(self) -> bool:
        return self.is_element_present(self.ITEM_REMOVED_MESSAGE, timeout=3)
