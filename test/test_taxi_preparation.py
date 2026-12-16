import allure
import pytest

from data import BOOK_BUTTON, CUSTOM_MODE, DRIVE_TRANSPORT, FAST_MODE, MODE_SWITCHES, TAXI_BUTTON, TRANSPORTS


@allure.feature("Подготовка к заказу такси")
class TestTaxiPreparation:
    @pytest.mark.parametrize("initial,target", MODE_SWITCHES)
    @allure.title("Переключение маршрута меняет активный режим")
    def test_mode_switch_changes_active_mode(self, built_route, initial, target):
        built_route.select_mode(initial)
        built_route.select_mode(target)
        assert built_route.active_mode() == target

    @pytest.mark.parametrize("initial,target", MODE_SWITCHES)
    @allure.title("Переключение маршрута меняет отображаемую стоимость")
    def test_mode_switch_changes_price(self, built_route, initial, target):
        built_route.select_mode(initial)
        previous_price = built_route.route_price()
        built_route.select_mode(target)
        built_route.wait_for_price_change(previous_price)
        assert built_route.route_price() != previous_price

    @pytest.mark.parametrize("initial,target", MODE_SWITCHES)
    @allure.title("Переключение маршрута меняет отображаемое число минут: ожидание требует уточнения")
    def test_mode_switch_changes_displayed_duration(self, built_route, initial, target):
        built_route.select_mode(initial)
        previous_price = built_route.route_price()
        previous_duration = built_route.route_duration()
        built_route.select_mode(target)
        built_route.wait_for_price_change(previous_price)
        assert built_route.route_duration() != previous_duration

    @allure.title("Свой маршрут включает все шесть типов передвижения")
    def test_custom_mode_enables_transports(self, built_route):
        built_route.select_mode(CUSTOM_MODE)
        mode = built_route.active_mode()
        classes = built_route.transport_classes()
        assert mode == CUSTOM_MODE
        assert len(classes) == len(TRANSPORTS)
        assert all("disabled" not in value.split() for value in classes)

    @pytest.mark.parametrize("transport", TRANSPORTS)
    @allure.title("Выбор типа передвижения в своём маршруте")
    def test_select_custom_transport(self, built_route, transport):
        built_route.select_mode(CUSTOM_MODE)
        built_route.select_transport(transport)
        assert "active" in built_route.active_transport_class(transport).split()

    @allure.title("Быстрый маршрут позволяет вызвать такси")
    def test_fast_route_has_taxi_button(self, built_route):
        built_route.select_mode(FAST_MODE)
        assert built_route.action_button() == (TAXI_BUTTON, True)

    @allure.title("Свой маршрут с Драйв позволяет забронировать машину")
    def test_drive_has_booking_button(self, built_route):
        built_route.select_mode(CUSTOM_MODE)
        built_route.select_transport(DRIVE_TRANSPORT)
        assert built_route.action_button() == (BOOK_BUTTON, True)
