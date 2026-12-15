import allure
import pytest

from data import ROUTES


@allure.feature("Отрисовка маршрута")
class TestRoutePoints:
    @pytest.mark.parametrize("origin,destination", ROUTES)
    @allure.title("Две точки на карте для разных адресов")
    def test_two_route_points(self, route_page, origin, destination):
        route_page.build_route(origin, destination)
        assert route_page.route_point_count() == 2
