from playwright.sync_api import Page

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.increase_btn = page.get_by_role("button", name="Увеличить количество")
        self.clear_cart_btn = page.get_by_role("button", name="Очистить корзину")
        self.pay_btn = page.get_by_role("button", name="Оплатить сейчас")
        self.empty_cart_title = page.get_by_text("Корзина пуста")
        self.back_btn = page.get_by_role("link", name="Вернуться назад")
        self.total_count_text = page.locator("text=Всего пицц:")
        self.order_success_msg = page.get_by_text("Заказ оформлен! 🎉", exact=False)

    def increase_quantity(self, times: int = 1):
        for _ in range(times):
            self.increase_btn.first.click()

    def clear_cart(self):
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.clear_cart_btn.click()

    def click_pay(self):
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.pay_btn.click()