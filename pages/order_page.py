import allure

from data import ARRIVAL_TEXT
from locators.page_locators import OrderLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step("Прочитать заголовок заказа")
    def waiting_title(self):
        return self.text(OrderLocators.TITLE)

    @allure.step("Прочитать таймер поиска")
    def timer(self):
        return self.text(OrderLocators.TIMER)

    @allure.step("Проверить кнопки отмены и деталей")
    def action_buttons_displayed(self):
        return self.displayed(OrderLocators.CANCEL), self.displayed(OrderLocators.DETAILS)

    @allure.step("Дождаться окончания поиска машины")
    def wait_for_car(self):
        self.wait_text(OrderLocators.TITLE, ARRIVAL_TEXT, 60)

    @allure.step("Получить сведения о машине и водителе")
    def completed_order(self):
        return {
            "title": self.text(OrderLocators.TITLE),
            "number": self.text(OrderLocators.NUMBER),
            "car": self.displayed(OrderLocators.CAR),
            "driver": self.text(OrderLocators.DRIVER_NAME),
            "photo": self.displayed(OrderLocators.DRIVER_PHOTO),
            "rating": self.text(OrderLocators.RATING),
        }

    @allure.step("Открыть детали поездки")
    def open_details(self):
        self.click(OrderLocators.DETAILS)
        self.visible(OrderLocators.DETAILS_BLOCK)

    @allure.step("Прочитать адреса, оплату и стоимость поездки")
    def details(self):
        return self.texts(OrderLocators.ADDRESSES), self.text(OrderLocators.PAYMENT), self.text(OrderLocators.COST)

    @allure.step("Отменить заказ")
    def cancel(self):
        self.click(OrderLocators.CANCEL)
        self.wait_hidden(OrderLocators.MODAL)

    @allure.step("Проверить закрытие окна заказа")
    def closed(self):
        return self.absent(OrderLocators.MODAL)
