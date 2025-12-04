from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.appiumby import AppiumBy

class MobileHelpers:
    def __init__(self, driver, timeout = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # ------------------------- Waits -------------------------
    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    # ------------------------- Interactions -------------------------
    def click(self, locator):
        el = self.wait_clickable(locator)
        el.click()
        return el
    
    def write(self, locator, text):
        el = self.wait_visible(locator)
        el.clear()
        el.send_keys(text)
        return el
    
    def get_text(self, locator):
        return self.wait_visible(locator).text
    
    # -------------------- Scrolls --------------------
    def scroll_to_text(self, text):
        return self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            f'new UiScrollable(new UiSelector().scrollable(true)).'
            f'scrollIntoView(new UiSelector().text("{text}"));'
        )

    def scroll_down(self):
        self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiScrollable(new UiSelector().scrollable(true)).scrollForward();'
        )