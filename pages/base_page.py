import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import TimeoutException
from config import Config


class BasePage:
    """Базовый класс для всех PageObject-классов."""

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.DEFAULT_TIMEOUT)

    def find_element(self, locator: tuple) -> WebElement:
        """Поиск одного элемента с ожиданием."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator: tuple) -> list:
        """Поиск нескольких элементов с ожиданием."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator: tuple) -> None:
        """
        Клик по элементу с прокруткой и обработкой перехвата.
        """
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )
        time.sleep(0.7)

        element.click()

    def input_text(self, locator: tuple, text: str) -> None:
        """Ввод текста в поле."""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        """Получение текста элемента."""
        return self.find_element(locator).text

    def is_element_present(self, locator: tuple, timeout: int = 2) -> bool:
        """Проверка наличия элемента на странице."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_element_visible(self, locator: tuple, timeout: int = 2) -> bool:
        """Проверка видимости элемента."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def get_current_url(self) -> str:
        """Получение текущего URL."""
        return self.driver.current_url
