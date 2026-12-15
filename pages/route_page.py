import allure

from data import TRANSPORTS
from urls import BASE_URL
from locators.page_locators import RouteLocators
from pages.base_page import BasePage


class RoutePage(BasePage):
    @allure.step("Открыть Яндекс.Маршруты")
    def open(self):
        self.open_url(BASE_URL)
        self.visible(RouteLocators.FROM)

    @allure.step("Построить маршрут: {origin} — {destination}")
    def build_route(self, origin, destination):
        self.fill(RouteLocators.FROM, origin)
        self.fill(RouteLocators.TO, destination)
        self.click(RouteLocators.FROM)
        self.visible(RouteLocators.RESULTS)

    @allure.step("Получить количество точек маршрута")
    def route_point_count(self):
        return self.visible_count(RouteLocators.POINTS)

    @allure.step("Проверить отображение блока маршрута")
    def route_block_displayed(self):
        return self.displayed(RouteLocators.MODES) and self.displayed(RouteLocators.RESULTS)

    @allure.step("Прочитать информацию о маршруте")
    def result_text(self):
        return self.text(RouteLocators.RESULTS)

    @allure.step("Выбрать вид маршрута {name}")
    def select_mode(self, name):
        self.click(self.format_locator(RouteLocators.MODE, name=name))
        self.wait_text(RouteLocators.ACTIVE_MODE, name)

    @allure.step("Получить активный вид маршрута")
    def active_mode(self):
        return self.text(RouteLocators.ACTIVE_MODE)

    @allure.step("Прочитать стоимость маршрута")
    def route_price(self):
        return self.text(RouteLocators.PRICE)

    @allure.step("Прочитать время маршрута")
    def route_duration(self):
        return self.text(RouteLocators.DURATION)

    @allure.step("Получить состояние типов передвижения")
    def transport_classes(self):
        return self.classes(RouteLocators.TRANSPORTS)

    @allure.step("Выбрать тип передвижения {name}")
    def select_transport(self, name):
        self.click(self.format_locator(RouteLocators.TRANSPORT, index=TRANSPORTS.index(name) + 1))

    @allure.step("Получить состояние типа передвижения {name}")
    def active_transport_class(self, name):
        return self.attribute(self.format_locator(RouteLocators.TRANSPORT, index=TRANSPORTS.index(name) + 1), "class")

    @allure.step("Проверить кнопку заказа")
    def action_button(self):
        return self.text(RouteLocators.ACTION), self.enabled(RouteLocators.ACTION)

    @allure.step("Вызвать такси")
    def call_taxi(self):
        self.click(RouteLocators.ACTION)

    @allure.step("Дождаться изменения отображаемой стоимости")
    def wait_for_price_change(self, previous_price):
        self.wait_text_change(RouteLocators.PRICE, previous_price)
