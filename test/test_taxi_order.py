import re

import allure

from data import ADDRESSES, ARRIVAL_PATTERN, CASH, COST_PREFIX, RATING_PATTERN, SEARCH_TITLE, TIMER_PATTERN
from pages.order_page import OrderPage


@allure.feature("Полный сценарий заказа такси")
class TestTaxiOrder:
    @allure.title("Рабочий тариф со столиком: поиск, машина, детали, отмена")
    def test_work_tariff_order_full_flow(self, driver, taxi_page):
        order_page = OrderPage(driver)
        taxi_page.choose_work_tariff_with_table()
        assert taxi_page.table_selected()
        price = taxi_page.selected_price()
        assert taxi_page.payment() == CASH
        taxi_page.order()
        assert order_page.waiting_title() == SEARCH_TITLE
        assert re.fullmatch(TIMER_PATTERN, order_page.timer())
        assert order_page.action_buttons_displayed() == (True, True)
        order_page.wait_for_car()
        completed = order_page.completed_order()
        assert re.fullmatch(ARRIVAL_PATTERN, completed["title"].strip())
        assert completed["number"]
        assert completed["car"]
        assert completed["driver"]
        assert completed["photo"]
        assert re.fullmatch(RATING_PATTERN, completed["rating"])
        assert order_page.action_buttons_displayed() == (True, True)
        order_page.open_details()
        addresses, payment, cost = order_page.details()
        assert addresses == list(ADDRESSES)
        assert payment == CASH
        assert cost.replace(" ", "") == COST_PREFIX + price.replace(" ", "")
        order_page.cancel()
        assert order_page.closed()
