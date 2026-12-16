import allure
import pytest

from data import PAYMENT_LABEL, PHONE_LABEL, REQUIREMENTS_LABEL, TARIFFS
from helpers import tariff_cases


@allure.feature("Тарифы такси")
class TestTaxiTariffs:
    @allure.title("В форме заказа шесть тарифов, один активный")
    def test_six_tariffs_with_one_active(self, taxi_page):
        titles = taxi_page.tariff_titles()
        active_tariffs = taxi_page.active_tariffs()
        assert titles == list(TARIFFS)
        assert len(active_tariffs) == 1

    @pytest.mark.parametrize("tariff,description", tariff_cases())
    @allure.title("Подсказка тарифа соответствует ТЗ")
    def test_tariff_description(self, taxi_page, tariff, description):
        assert taxi_page.tariff_description(tariff) == description

    @allure.title("Под тарифами отображаются все поля заказа")
    def test_order_fields(self, taxi_page):
        phone, payment, comment, requirements = taxi_page.order_fields()
        assert phone == PHONE_LABEL
        assert payment.startswith(PAYMENT_LABEL)
        assert comment
        assert requirements == REQUIREMENTS_LABEL
