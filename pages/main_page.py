from playwright.sync_api import Page

class MainPage:
    URL = "https://vittu225.github.io/pizzaStore/"

    def __init__(self, page: Page):
        self.page = page
        # Локаторы элементов главной страницы:
        self.search_input = page.get_by_role("textbox", name="Поиск пиццы")
        self.clear_search_btn = page.get_by_role("button", name="Очистить поиск")
        self.add_buttons = page.get_by_role("button", name="Добавить")
        self.pizza_titles = page.locator("h4")  # заголовки карточек пицц
        self.cart_link = page.locator("a[href*='cart']")  # кнопка перехода в корзину в шапке

    def open(self):
        self.page.goto(self.URL)

    def select_category(self, category_name: str):
        self.page.get_by_text(category_name, exact=True).click()

    def search_pizza(self, query: str):
        self.search_input.fill(query)

    def clear_search(self):
        self.clear_search_btn.click()

    def add_first_pizza_to_cart(self):
        self.add_buttons.first.click()

    def go_to_cart(self):
        self.cart_link.click()