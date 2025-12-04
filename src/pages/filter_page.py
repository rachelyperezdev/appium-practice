from utils.helpers import MobileHelpers
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class FilterPage:
    # ------------------- Locators -------------------
    FILTER_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Filter")
    SEARCH_BAR = (AppiumBy.ID, "android:id/search_src_text")

    # ------------------- Controller -------------------
    def __init__(self, driver):
        self.driver = driver
        self.h = MobileHelpers(driver)
        
    # ------------------- Navigation -------------------
    def open_filter_view(self):
        self.h.click(self.FILTER_BUTTON)

    # ------------------- Interactions -------------------
    def type_search(self, text: str):
        self.h.write(self.SEARCH_BAR, text)

    def wait_for_result(self, expected_text: str, timeout=5):
        try:
            locator = (AppiumBy.XPATH, f"//android.widget.TextView[@text='{expected_text}']")
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return element.text
        except:
            return None