from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import MobileHelpers

class ViewsPage:
    # ------------------- Locators -------------------
    VIEWS_BUTTON = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Views")')
    LIST_TITLE = (AppiumBy.ACCESSIBILITY_ID, "Lists")
    CONTROLS_BUTTON = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Controls")')
    POPUP_MENU = (AppiumBy.ACCESSIBILITY_ID, 'Popup Menu')
    SEARCH_BUTTON = (AppiumBy.ACCESSIBILITY_ID, 'Search View')

    # ------------------- Controller -------------------
    def __init__(self, driver):
        self.driver = driver
        self.h = MobileHelpers(driver)

    # ------------------- Navigation -------------------
    def open_option_by_locator(self, locator):
        return self.h.click(locator)
    
    # ------------------- Actions -------------------
    def is_visible(self, locator):
        return self.driver.find_element(*locator).is_displayed()
    
    def get_text(self, locator):
        return self.driver.find_element(*locator).text

    # ------------------- Scroll ------------------- 
    def scroll_down(self):
        self.h.scroll_down()

    def scroll_to_option(self, text):
        return self.h.scroll_to_text(text)