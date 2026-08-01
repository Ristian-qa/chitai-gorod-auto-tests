# Автоматизация тестирования интернет-магазина «Читай-город»
Прикладываю ссылка на проект по ручному тестированию
https://pupu-lala.yonote.ru/share/fcdd61b1-a02a-46da-a03a-a698255327ff

# Стек технологий

| Компонент | Технология |
| :--- | :--- |
| Язык программирования | Python 3.14 |
| Фреймворк для тестов | pytest 9.0 |
| UI-автоматизация | Selenium WebDriver |
| API-тестирование | requests + subprocess (cURL) |
| Управление зависимостями | pip + requirements.txt |
| Отчеты | Allure |
| Версионирование | Git + GitHub |

# Структура проекта
chitai-gorod-auto-tests/
├── .env # Переменные окружения (токен, куки)
├── .env.example # Шаблон для .env
├── .gitignore # Игнорируемые файлы
├── README.md # Описание проекта
├── requirements.txt # Зависимости
├── pytest.ini # Настройки pytest
├── config.py # Конфигурация проекта
├── conftest.py # Фикстуры pytest
├── pages/ # PageObject-классы
│ ├── base_page.py # Базовый класс для страниц
│ ├── search_page.py # Страница поиска
│ ├── cart_page.py # Страница корзины
│ └── checkout_page.py # Страница оформления заказа
├── tests/ # Тесты
│ ├── test_ui.py # UI-тесты (8 шт.)
│ └── test_api.py # API-тесты (5 шт.)
└── utils/ # Вспомогательные утилиты
├── api_client.py # Клиент для API-запросов
├── helpers.py # Генераторы тестовых данных
└── token_loader.py # Загрузка токена из .env

# Установка и запуск

1. Клонирование репозитория

git clone https://github.com/Ristian-qa/chitai-gorod-auto-tests.git
cd chitai-gorod-auto-tests
2. Создание и активация виртуального окружения
bash
# Создание виртуального окружения
python3 -m venv venv

# Активация (Mac/Linux)
source venv/bin/activate

# Активация (Windows)
venv\Scripts\activate
3. Установка зависимостей
bash
pip install -r requirements.txt
4. Настройка переменных окружения
Скопируйте файл .env.example в .env и заполните его:

cp .env.example .env
Откройте .env и укажите:

env
BASE_URL=https://chitai-gorod.ru
API_URL=https://web-agr.chitai-gorod.ru
TEST_PHONE=+79998887766
HEADLESS_MODE=false
DEFAULT_TIMEOUT=10
IMPLICIT_WAIT=5
PAGE_LOAD_TIMEOUT=30
ACCESS_TOKEN=ваш_токен_авторизации
COOKIES_JSON=[{"name":"sessionid","value":"...","domain":".chitai-gorod.ru","path":"/"}]

- Для работы API-тестов необходимо указать актуальный ACCESS_TOKEN. Токен можно получить из кук браузера после авторизации на сайте.

# Запуск тестов
1. Запуск всех тестов
pytest -v

2. Запуск только UI-тестов
pytest -v -m ui

3. Запуск только API-тестов
pytest -v -m api

4. Запуск конкретного теста
pytest -v -k "test_search_by_title"

5. Запуск с Allure-отчётом
# Установка Allure (Mac)
brew install allure

# Запуск тестов с сохранением результатов
pytest -v --alluredir=allure-results

# Просмотр отчёта
allure serve allure-results
📊 Результаты тестирования
Тип тестов	Количество	Статус
UI-тесты	8	✅ Все проходят
API-тесты	5	✅ Все проходят
Итого	13	✅ 100% успешно

# Известные ограничения
Авторизация в UI-тестах
В ходе работы была предпринята попытка автоматизировать авторизацию через подстановку cookies в браузер (фикстура authorized_driver). Однако при переходе на страницу оформления заказа (/checkout) сайт повторно запрашивает авторизацию (SMS-код), даже если cookies успешно подложены.

Это связано с особенностями безопасности сайта «Читай-город»:
- Двухфакторная аутентификация (SMS) обязательна для критических действий
- Cookies недостаточно для полноценной авторизации на всех этапах

Решение в проекте:
- Тесты, требующие авторизации (test_checkout_order), проверяют только наличие и кликабельность кнопки «Оформить заказ»
- Полноценное тестирование оформления заказа выполнено вручную и задокументировано в отчёте

# API-тесты и токены
Bearer-токен для API имеет ограниченный срок действия (1 час)
Для запуска API-тестов необходимо обновлять ACCESS_TOKEN в .env перед каждым запуском


# Список тестов
- UI-тесты (test_ui.py)
        Тест	                            Описание
test_search_by_title	            Поиск товара по названию
test_search_by_author	            Поиск товара по автору
test_search_empty_query  	        Поиск с пустым запросом
test_add_to_cart	                Добавление товара в корзину
test_delete_from_cart	            Удаление товара из корзины
test_change_quantity_in_cart	    Изменение количества товара
test_total_price_recalculation	    Пересчет итоговой суммы
test_checkout_order	                Переход к оформлению заказа
- API-тесты (test_api.py)
        Тест	                            Описание
test_search_by_title	           Поиск товара через API
test_search_empty_query	           Поиск с пустым запросом (негативный)
test_search_long_query	           Поиск с длинным запросом (негативный)
test_add_to_cart	               Добавление товара в корзину через API
test_add_to_cart_invalid_offer	   Добавление несуществующего товара (негативный)


- Требования
Python 3.14 или выше
Google Chrome (последняя версия)
ChromeDriver (автоматически устанавливается через webdriver-manager)
Установленные зависимости из requirements.txt

- Примечания
Авторизация: UI-тесты используют cookies для авторизации, API-тесты — Bearer-токен.
Срок действия токена: Bearer-токен живёт 1 час. При необходимости обновите его в .env.
Стабильность: Все тесты проходят при многократном запуске.

Лицензия
MIT License
