import allure
import pytest

from data import ADDRESSES, ROUTES, SAME_ADDRESS_RESULT


@allure.feature("Блок выбора маршрута")
class TestRouteBlock:
    @pytest.mark.parametrize("origin,destination", ROUTES)
    @allure.title("Блок выбора маршрута для разных адресов")
    def test_route_block_for_different_addresses(self, route_page, origin, destination):
        route_page.build_route(origin, destination)
        assert route_page.route_block_displayed()

    @pytest.mark.parametrize("address", ADDRESSES)
    @allure.title("Бесплатный маршрут за ноль минут для одинаковых адресов")
    def test_same_address_result(self, route_page, address):
        route_page.build_route(address, address)
        block_displayed = route_page.route_block_displayed()
        result = route_page.result_text()
        assert block_displayed
        assert result == SAME_ADDRESS_RESULT
