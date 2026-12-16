import re

import allure

from data import ADDRESSES, ARRIVAL_PATTERN, CASH, COST_PREFIX, RATING_PATTERN, SEARCH_TITLE, TIMER_PATTERN


@allure.feature("Заказ такси")
class TestTaxiOrder:
    @allure.title("В Рабочем тарифе выбран столик для ноутбука")
    def test_work_tariff_table_selected(self, work_tariff):
        selected = work_tariff.table_selected()
        assert selected

    @allure.title("После заказа открывается окно поиска машины")
    def test_order_opens_search_window(self, taxi_order):
        page = taxi_order["page"]
        title = page.waiting_title()
        timer = page.timer()
        buttons = page.action_buttons_displayed()
        assert title == SEARCH_TITLE
        assert re.fullmatch(TIMER_PATTERN, timer)
        assert buttons == (True, True)

    @allure.title("После поиска отображаются сведения о машине и водителе")
    def test_completed_order_displays_car_and_driver(self, completed_taxi_order):
        page = completed_taxi_order["page"]
        completed = page.completed_order()
        buttons = page.action_buttons_displayed()
        assert re.fullmatch(ARRIVAL_PATTERN, completed["title"].strip())
        assert completed["number"]
        assert completed["car"]
        assert completed["driver"]
        assert completed["photo"]
        assert re.fullmatch(RATING_PATTERN, completed["rating"])
        assert buttons == (True, True)

    @allure.title("В деталях заказа указаны введённые адреса")
    def test_order_details_display_route_addresses(self, taxi_order_details):
        addresses, _, _ = taxi_order_details["page"].details()
        assert addresses == list(ADDRESSES)

    @allure.title("В деталях заказа указан выбранный способ оплаты")
    def test_order_details_display_payment(self, taxi_order_details):
        _, payment, _ = taxi_order_details["page"].details()
        assert payment == CASH
        assert payment == taxi_order_details["payment"]

    @allure.title("Стоимость в деталях совпадает со стоимостью выбранного тарифа")
    def test_order_details_price_matches_selected_tariff(self, taxi_order_details):
        _, _, cost = taxi_order_details["page"].details()
        expected_price = taxi_order_details["price"]
        assert cost.replace(" ", "") == COST_PREFIX + expected_price.replace(" ", "")

    @allure.title("Отмена закрывает окно заказа")
    def test_cancel_closes_order_window(self, completed_taxi_order):
        page = completed_taxi_order["page"]
        page.cancel()
        closed = page.closed()
        assert closed
