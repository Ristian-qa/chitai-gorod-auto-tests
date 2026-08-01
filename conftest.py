import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config import Config
from utils.api_client import APIClient


@pytest.fixture(scope="function")
def driver():
    """Фикстура для создания драйвера браузера"""
    options = Options()
    if Config.HEADLESS_MODE:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)

    driver.get(Config.BASE_URL)

    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def authorized_driver(driver):
    """Фикстура для авторизованного драйвера"""
    cookies = Config.get_cookies()
    if not cookies:
        pytest.skip("Cookies не найдены. Добавьте COOKIES_JSON в .env файл")

    driver.get(Config.BASE_URL)
    for cookie in cookies:
        cookie.pop("sameSite", None)
        cookie.pop("expirationDate", None)
        cookie.pop("hostOnly", None)
        cookie.pop("session", None)
        cookie.pop("secure", None)
        try:
            driver.add_cookie(cookie)
        except Exception as e:
            print(f"Не удалось добавить cookie {cookie.get('name')}: {e}")

    driver.refresh()
    return driver


@pytest.fixture(scope="session")
def auth_cookies():
    """Фикстура для получения cookies для API-запросов"""
    return Config.get_cookies()


@pytest.fixture(scope="function")
def api_client(auth_cookies):
    """
    Фикстура для API-клиента.
    Создает экземпляр APIClient с cookies для авторизации.
    """
    client = APIClient(Config.API_URL, auth_cookies)
    return client
