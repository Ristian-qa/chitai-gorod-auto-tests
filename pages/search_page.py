import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage


class SearchPage(BasePage):
    """Класс для страницы поиска."""

    # === ЛОКАТОРЫ (рабочие) ===
    SEARCH_INPUT = (By.CSS_SELECTOR, "#app-search")
    SEARCH_BUTTON = (By.CSS_SELECTOR, ".search-form__button-search")
    PRODUCT_CARDS = (By.CSS_SELECTOR, "[data-testid-product-item]")
    PRODUCT_TITLE = (By.CSS_SELECTOR, ".product-card__title")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".product-mini-card-price__price")
    EMPTY_RESULT = (By.CSS_SELECTOR, ".empty-result")
    SUGGEST_LIST = (By.CSS_SELECTOR, ".suggest-list .suggest-item")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, ".product-buttons__main-action")

    def search(self, query: str) -> None:
        self.input_text(self.SEARCH_INPUT, query)
        self.find_element(self.SEARCH_INPUT).send_keys(Keys.RETURN)
        time.sleep(2)

    def get_product_count(self) -> int:
        cards = self.find_elements(self.PRODUCT_CARDS)
        return len(cards)

    def get_product_titles(self) -> list:
        titles = self.find_elements(self.PRODUCT_TITLE)
        return [title.text for title in titles]

    def add_first_product_to_cart(self) -> None:
        cards = self.find_elements(self.PRODUCT_CARDS)
        if not cards:
            return

        add_button = cards[0].find_element(
            By.CSS_SELECTOR,
            ".product-buttons__main-action"
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            add_button
        )
        time.sleep(0.7)

        try:
            add_button.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", add_button)

        time.sleep(1)

    def get_suggestions(self) -> list:
        suggests = self.find_elements(self.SUGGEST_LIST)
        return [suggest.text for suggest in suggests]
