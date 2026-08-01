import pytest
import time
from pages.search_page import SearchPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


# UI Тесты для поиска

@pytest.mark.ui
class TestSearchUI:
    """UI-тесты для функции поиска товара"""

    @pytest.mark.smoke
    @pytest.mark.positive
    def test_search_by_title(self, driver):
        """Проверка базового поиска товара по названию."""
        search_page = SearchPage(driver)

        search_page.search("Война и мир")

        product_count = search_page.get_product_count()
        assert product_count > 0, "Товары не найдены"

        titles = search_page.get_product_titles()
        found = any(
            "Война" in title and "мир" in title.lower()
            for title in titles
        )
        assert found, "Искомая книга не найдена в выдаче"

    @pytest.mark.positive
    def test_search_by_author(self, driver):
        """Поиск книг по фамилии автора."""
        search_page = SearchPage(driver)

        search_page.search("Достоевский")

        assert search_page.get_product_count() > 0, "Книги автора не найдены"

    @pytest.mark.negative
    def test_search_empty_query(self, driver):
        """Поиск с пустым запросом."""
        search_page = SearchPage(driver)

        search_page.search("")

        assert search_page.is_element_present(
            search_page.SEARCH_INPUT
        ), "Страница не загрузилась"

        current_url = search_page.get_current_url()
        assert "error" not in current_url.lower(), "Страница вернула ошибку"


# UI Тесты для корзины

@pytest.mark.ui
class TestCartUI:
    """UI-тесты для функции добавления товара в корзину"""

    @pytest.mark.smoke
    @pytest.mark.positive
    def test_add_to_cart(self, driver):
        """Проверка добавления товара в корзину."""
        search_page = SearchPage(driver)
        cart_page = CartPage(driver)

        search_page.search("Война и мир")
        assert search_page.get_product_count() > 0, "Книга не найдена"

        search_page.add_first_product_to_cart()

        cart_count = cart_page.get_cart_count()
        assert cart_count > 0, "Товар не добавлен в корзину"

    @pytest.mark.positive
    def test_delete_from_cart(self, driver):
        """Удаление товара из корзины."""
        search_page = SearchPage(driver)
        cart_page = CartPage(driver)

        search_page.search("Война и мир")
        search_page.add_first_product_to_cart()
        assert cart_page.get_cart_count() > 0, "Товар не добавлен"

        cart_page.open_cart()
        time.sleep(2)

        items_count = cart_page.get_cart_items_count()
        assert items_count > 0, "В корзине нет товаров для удаления"

        cart_page.delete_item()
        time.sleep(2)

        assert cart_page.is_item_removed(), (
            "Сообщение об удалении товара не появилось"
        )

    @pytest.mark.positive
    def test_change_quantity_in_cart(self, driver):
        """Проверка изменения количества товара в корзине."""
        search_page = SearchPage(driver)
        cart_page = CartPage(driver)

        # 1. Добавляем товар
        search_page.search("Война и мир")
        search_page.add_first_product_to_cart()
        assert cart_page.get_cart_count() > 0, "Товар не добавлен"

        # 2. Открываем корзину
        cart_page.open_cart()
        time.sleep(2)

        # 3. Проверяем, что товар один
        initial_quantity = cart_page.get_item_quantity()
        assert initial_quantity == 1, "Начальное количество не равно 1"

        # 4. Меняем количество на 2
        cart_page.change_quantity(2)
        time.sleep(1)

        # 5. Проверяем, что количество изменилось
        new_quantity = cart_page.get_item_quantity()
        assert new_quantity == 2, f"Ожидалось 2, получено {new_quantity}"

    @pytest.mark.positive
    def test_total_price_recalculation(self, driver):
        """Проверка пересчета итоговой суммы при изменении количества."""
        search_page = SearchPage(driver)
        cart_page = CartPage(driver)

        # 1. Добавляем товар
        search_page.search("Война и мир")
        search_page.add_first_product_to_cart()
        assert cart_page.get_cart_count() > 0, "Товар не добавлен"

        # 2. Открываем корзину
        cart_page.open_cart()
        time.sleep(2)

        # 3. Запоминаем цену и итог
        price = cart_page.get_item_price()
        total = cart_page.get_total_price()
        assert price and total, "Цена или итог не получены"

        # 4. Меняем количество на 2
        cart_page.change_quantity(2)
        time.sleep(1)

        # 5. Проверяем, что итог изменился
        new_total = cart_page.get_total_price()
        assert new_total != total, "Итог не пересчитался"


# UI Тесты для оформления заказа

@pytest.mark.ui
class TestCheckoutUI:
    """UI-тесты для функции оформления заказа"""

    @pytest.mark.smoke
    @pytest.mark.positive
    def test_checkout_order(self, authorized_driver):
        """Проверка кнопки 'Оформить заказ'."""
        search_page = SearchPage(authorized_driver)
        cart_page = CartPage(authorized_driver)
        checkout_page = CheckoutPage(authorized_driver)

        search_page.search("Война и мир")
        search_page.add_first_product_to_cart()
        assert cart_page.get_cart_count() > 0, "Товар не добавлен"

        cart_page.open_cart()
        cart_page.go_to_checkout()

        # Проверяем, что кнопка "Оформить заказ" кликабельна
        assert checkout_page.is_order_button_clickable(), (
            "Кнопка 'Оформить заказ' не кликабельна"
        )
