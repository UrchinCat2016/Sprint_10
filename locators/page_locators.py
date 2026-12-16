from selenium.webdriver.common.by import By


class RouteLocators:
    FROM = (By.ID, "from")
    TO = (By.ID, "to")
    MODES = (By.CSS_SELECTOR, ".modes-container")
    ACTIVE_MODE = (By.CSS_SELECTOR, ".mode.active")
    RESULTS = (By.CSS_SELECTOR, ".results-container")
    PRICE = (By.CSS_SELECTOR, ".results-text .text")
    DURATION = (By.CSS_SELECTOR, ".results-text .duration")
    ACTION = (By.CSS_SELECTOR, ".results-text button")
    TRANSPORTS = (By.CSS_SELECTOR, ".types-container .type")
    POINTS = (By.CSS_SELECTOR, "ymaps[class*='placemark-overlay']")
    MODE = (By.XPATH, "//div[@class='modes-container']/div[normalize-space()='{name}']")
    TRANSPORT = (By.CSS_SELECTOR, ".types-container .type:nth-child({index})")


class TaxiLocators:
    FORM = (By.CSS_SELECTOR, ".tariff-picker.shown")
    TITLES = (By.CSS_SELECTOR, ".tariff-picker.shown .tcard-title")
    ACTIVE_TITLES = (By.CSS_SELECTOR, ".tariff-picker.shown .tcard.active .tcard-title")
    CARD = (By.XPATH, "//div[contains(@class,'tcard')][div[@class='tcard-title' and text()='{name}']]")
    INFO = (By.XPATH, "//div[@class='tcard-title' and text()='{name}']/preceding-sibling::button")
    DESCRIPTION = (By.CSS_SELECTOR, ".__react_component_tooltip.show .i-dPrefix")
    PHONE = (By.CSS_SELECTOR, ".tariff-picker.shown .np-button")
    PAYMENT = (By.CSS_SELECTOR, ".tariff-picker.shown .pp-button")
    COMMENT = (By.ID, "comment")
    REQUIREMENTS = (By.CSS_SELECTOR, ".tariff-picker.shown .reqs-header")
    TABLE = (By.CSS_SELECTOR, ".tariff-picker.shown .r-sw .slider")
    TABLE_INPUT = (By.CSS_SELECTOR, ".tariff-picker.shown .switch-input")
    PRICE = (By.CSS_SELECTOR, ".tariff-picker.shown .tcard.active .tcard-price")
    PAYMENT_VALUE = (By.CSS_SELECTOR, ".tariff-picker.shown .pp-value-text")
    SUBMIT = (By.CSS_SELECTOR, "button.smart-button")


class OrderLocators:
    MODAL = (By.CSS_SELECTOR, ".order.shown")
    TITLE = (By.CSS_SELECTOR, ".order.shown .order-header-title")
    TIMER = (By.CSS_SELECTOR, ".order.shown .order-header-time")
    NUMBER = (By.CSS_SELECTOR, ".order.shown .order-number .number")
    CAR = (By.CSS_SELECTOR, ".order.shown .order-number img")
    DRIVER_NAME = (By.CSS_SELECTOR, ".order.shown .order-btn-group:first-child > div:last-child")
    DRIVER_PHOTO = (By.CSS_SELECTOR, ".order.shown .order-btn-group:first-child img")
    RATING = (By.CSS_SELECTOR, ".order.shown .order-btn-rating")
    CANCEL = (By.XPATH, "//div[contains(@class,'order-btn-group')][div[text()='Отменить']]/button")
    DETAILS = (By.XPATH, "//div[contains(@class,'order-btn-group')][div[text()='Детали']]/button")
    DETAILS_BLOCK = (By.CSS_SELECTOR, ".order.shown .order-details")
    ADDRESSES = (By.CSS_SELECTOR, ".order.shown .order-details-row:nth-child(-n+2) .o-d-h")
    PAYMENT = (By.CSS_SELECTOR, ".order.shown .order-details-row:nth-child(3) .o-d-h")
    COST = (By.CSS_SELECTOR, ".order.shown .order-details-row:last-child .o-d-sh")
