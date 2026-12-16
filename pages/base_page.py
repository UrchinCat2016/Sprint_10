from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def fill(self, locator, value):
        field = self.visible(locator)
        field.clear()
        field.send_keys(value)

    def text(self, locator):
        return " ".join(self.visible(locator).text.split())

    def texts(self, locator):
        return [element.text for element in self.wait.until(EC.visibility_of_all_elements_located(locator))]

    def attribute(self, locator, name):
        return self.visible(locator).get_attribute(name)

    def hover(self, locator):
        ActionChains(self.driver).move_to_element(self.visible(locator)).perform()

    def text_on_hover(self, locator, tooltip_locator):
        def tooltip_text(driver):
            self.hover(locator)
            tooltip = EC.visibility_of_element_located(tooltip_locator)(driver)
            return " ".join(tooltip.text.split()) if tooltip else False

        return self.wait.until(tooltip_text)

    def enabled(self, locator):
        return self.visible(locator).is_enabled()

    def displayed(self, locator):
        return self.visible(locator).is_displayed()

    def wait_text(self, locator, text, timeout=20):
        WebDriverWait(self.driver, timeout).until(EC.text_to_be_present_in_element(locator, text))

    def wait_hidden(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))

    @staticmethod
    def format_locator(locator, **values):
        return locator[0], locator[1].format(**values)

    def screenshot(self):
        return self.driver.get_screenshot_as_png()

    def open_url(self, url):
        self.driver.get(url)

    def visible_count(self, locator):
        return len(self.wait.until(EC.visibility_of_all_elements_located(locator)))

    def classes(self, locator):
        return [element.get_attribute("class") for element in self.wait.until(EC.presence_of_all_elements_located(locator))]

    def selected(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator)).is_selected()

    def absent(self, locator):
        return not self.driver.find_elements(*locator)

    def wait_text_change(self, locator, previous_text):
        self.wait.until(lambda _: self.text(locator) != previous_text)
