from utils.helpers import MobileHelpers
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PopupPage:
    # ------------------- Locators -------------------
    MAKE_A_POPUP = (AppiumBy.ACCESSIBILITY_ID, 'Make a Popup!')
    ADD_TOAST = (AppiumBy.XPATH, '//android.widget.Toast[@text="Clicked popup menu item Add"]')

    # ------------------- Controller -------------------
    def __init__(self, driver):
        self.driver = driver
        self.h = MobileHelpers(driver)

    # ------------------- Interactions -------------------
    def tap_make_a_popup(self):
        self.h.click(self.MAKE_A_POPUP)

    def select_option(self, option_text: str):
        locator = (AppiumBy.XPATH, f"//android.widget.TextView[@text='{option_text}']")
        return self.h.click(locator)
    
    def wait_for_add_toast(self, timeout = 3):
        try:
            toast = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(self.ADD_TOAST)
            )
            return toast.text
        except:
            return None