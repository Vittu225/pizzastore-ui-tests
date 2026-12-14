import pytest
from playwright.sync_api import Page, expect
from pages.main_page import MainPage
from pages.cart_page import CartPage

def test_search_pizza_positive(page: Page):
    """Позитивный поиск: вводим 'ветчина' и проверяем, что остались только подходящие пиццы."""
    main_page = MainPage(page)
    main_page.open()

    main_page.search_pizza("ветчина")
    expect(main_page.pizza_titles.first).to_contain_text("ветчина", ignore_case=True)

    main_page.clear_search()
    expect(main_page.search_input).to_have_value("")
    expect(main_page.pizza_titles.nth(1)).to_be_visible()  

def test_search_pizza_not_found(page: Page):
    """Негативный поиск: вводим несуществующее название и проверяем, что карточек нет."""
    main_page = MainPage(page)
    main_page.open()

    main_page.search_pizza("фигня123")
    expect(main_page.pizza_titles).to_have_count(0)

@pytest.mark.parametrize("category", ["Мясные", "Вегетарианская", "Гриль", "Острые"])
def test_filter_by_category(page: Page, category: str):
    """Параметризованная проверка фильтрации по категориям с товарами."""
    main_page = MainPage(page)
    main_page.open()

    main_page.select_category(category)

    active_category = page.locator("li.active", has_text=category)
    expect(active_category).to_be_visible()
    expect(main_page.pizza_titles.first).to_be_visible()

def test_empty_category(page: Page):
    """Проверка пустой категории 'Закрытые': каталог корректно отображает 0 карточек."""
    main_page = MainPage(page)
    main_page.open()

    main_page.select_category("Закрытые")

    active_category = page.locator("li.active", has_text="Закрытые")
    expect(active_category).to_be_visible()
    expect(main_page.pizza_titles).to_have_count(0)

def test_add_pizza_and_increase_quantity_in_cart(page: Page):
    """Проверка добавления пиццы в корзину и увеличения её количества."""
    main_page = MainPage(page)
    cart_page = CartPage(page)

    main_page.open()
    main_page.add_first_pizza_to_cart()
    expect(main_page.cart_link).to_contain_text("1")

    main_page.go_to_cart()
    cart_page.increase_quantity(times=2)
    expect(cart_page.total_count_text).to_contain_text("3 шт.")

def test_clear_cart(page: Page):
    """Проверка полной очистки корзины."""
    main_page = MainPage(page)
    cart_page = CartPage(page)

    main_page.open()
    main_page.add_first_pizza_to_cart()
    main_page.go_to_cart()

    cart_page.clear_cart()
    expect(cart_page.empty_cart_title).to_be_visible()
    expect(cart_page.back_btn).to_be_visible()

def test_order_payment(page: Page):
    """Сквозной E2E-тест: оформление и оплата заказа из корзины."""
    main_page = MainPage(page)
    cart_page = CartPage(page)

    main_page.open()
    main_page.add_first_pizza_to_cart()
    main_page.go_to_cart()

    cart_page.click_pay()
    # Проверяем появление сообщения об оформлении заказа
    expect(cart_page.order_success_msg).to_be_visible()