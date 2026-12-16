import allure

from data import WORK_TARIFF
from locators.page_locators import TaxiLocators
from pages.base_page import BasePage


class TaxiPage(BasePage):
    @allure.step("Получить названия тарифов")
    def tariff_titles(self):
        self.visible(TaxiLocators.FORM)
        return self.texts(TaxiLocators.TITLES)

    @allure.step("Получить активные тарифы")
    def active_tariffs(self):
        return self.texts(TaxiLocators.ACTIVE_TITLES)

    @allure.step("Прочитать описание тарифа {name}")
    def tariff_description(self, name):
        self.click(self.format_locator(TaxiLocators.CARD, name=name))
        self.hover(TaxiLocators.PHONE)
        return self.text_on_hover(
            self.format_locator(TaxiLocators.INFO, name=name), TaxiLocators.DESCRIPTION
        )

    @allure.step("Проверить поля заказа такси")
    def order_fields(self):
        return self.text(TaxiLocators.PHONE), self.text(TaxiLocators.PAYMENT), self.displayed(TaxiLocators.COMMENT), self.text(TaxiLocators.REQUIREMENTS)

    @allure.step("Выбрать Рабочий тариф и столик для ноутбука")
    def choose_work_tariff_with_table(self):
        self.click(self.format_locator(TaxiLocators.CARD, name=WORK_TARIFF))
        self.click(TaxiLocators.REQUIREMENTS)
        self.click(TaxiLocators.TABLE)

    @allure.step("Проверить выбор столика для ноутбука")
    def table_selected(self):
        return self.selected(TaxiLocators.TABLE_INPUT)

    @allure.step("Прочитать стоимость выбранного тарифа")
    def selected_price(self):
        return self.text(TaxiLocators.PRICE)

    @allure.step("Прочитать способ оплаты")
    def payment(self):
        return self.text(TaxiLocators.PAYMENT_VALUE)

    @allure.step("Нажать Ввести номер и заказать")
    def order(self):
        self.click(TaxiLocators.SUBMIT)
