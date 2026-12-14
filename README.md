# PizzaStore UI Automated Tests (Page Object Model)

Проект с автоматизированными E2E UI-тестами для веб-приложения [Vittu Pizza](vittu225.github.io/pizzaStore/) (React / TypeScript / Redux).  
Реализован с использованием паттерна **Page Object Model (POM)**.

## Стек технологий
* **Язык:** Python 3.12+
* **Тестовый фреймворк:** Pytest
* **Автоматизация браузера:** Playwright (`pytest-playwright`)
* **Паттерн проектирования:** Page Object Model (`pages/` + `tests/`)

## Покрытые тест-кейсы
* `test_search_pizza_positive` — поиск пиццы по названию с учётом debounce и проверка очистки поля поиска.
* `test_search_pizza_not_found` — негативный сценарий поиска несуществующего товара.
* `test_filter_by_category` — параметризованная проверка фильтрации каталога по категориям («Мясные», «Вегетарианская», «Гриль», «Острые»).
* `test_empty_category` — проверка корректного отображения пустой категории («Закрытые»).
* `test_add_pizza_and_increase_quantity_in_cart` — добавление пиццы в корзину, проверка счётчика в шапке и увеличения количества товаров.
* `test_clear_cart` — полная очистка корзины с подтверждением диалогового окна и проверкой экрана пустой корзины.
* `test_order_payment` — сквозной E2E-сценарий оформления и оплаты заказа из корзины.

## Структура проекта

    pizzastore-ui-tests/
    ├── pages/                 # Классы страниц (Page Object Model)
    │   ├── main_page.py       # Главная страница: поиск, категории, добавление в корзину
    │   └── cart_page.py       # Корзина: изменение количества, очистка, оплата
    ├── tests/                 # Тестовые сценарии
    │   └── test_pizzastore.py
    ├── .gitignore
    ├── requirements.txt
    └── README.md

## Инструкция по запуску

1. **Клонируйте репозиторий и создайте виртуальное окружение:**

       git clone https://github.com/Vittu225/pizzastore-ui-tests
       cd pizzastore-ui-tests
       python -m venv venv
       .\venv\Scripts\activate

2. **Установите зависимости и браузер Chromium:**

       pip install -r requirements.txt
       playwright install chromium

3. **Запустите тесты:**

       # В фоновом режиме (headless):
       pytest

       # С отображением окна браузера:
       pytest --headed