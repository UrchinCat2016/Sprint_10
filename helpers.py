import allure
import pytest

from data import TARIFFS, TARIFF_DEFECTS


@allure.step("Подготовить варианты проверки тарифов")
def tariff_cases():
    known_bugs = {
        name: pytest.mark.xfail(reason=reason, strict=True, raises=AssertionError)
        for name, reason in TARIFF_DEFECTS.items()
    }
    return [
        pytest.param(name, description, marks=known_bugs.get(name, ()), id=name)
        for name, description in TARIFFS.items()
    ]
