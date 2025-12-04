from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.helpers import MobileHelpers

class ControlsPage:
    # ------------------- Locators -------------------
    LIGHT_THEME_OPTION = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("1. Light Theme")')

    TEXT_FIELD = (AppiumBy.ID, "io.appium.android.apis:id/edit")
    CHECKBOX_1 = (AppiumBy.ACCESSIBILITY_ID, "Checkbox 1")
    RADIO_BUTTON_1 = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("io.appium.android.apis:id/radio1")')

    # ------------------- Controller -------------------
    def __init__(self, driver):
        self.driver = driver
        self.h = MobileHelpers(driver)

    # ------------------- Navigation -------------------
    def open_light_theme(self):
        return self.h.click(self.LIGHT_THEME_OPTION)
    
    # ------------------- Interactions -------------------
    def enter_text(self, text="Hola Mundo!"):
        self.h.write(self.TEXT_FIELD, text)
        return self.h.get_text(self.TEXT_FIELD)
    
    def tap_checkbox_1(self):
        self.h.click(self.CHECKBOX_1)

    def tap_radio_btn_1(self):
        self.h.click(self.RADIO_BUTTON_1)

    # ------------------- Validations -------------------
    def get_input_text(self):
        return self.h.get_text(self.TEXT_FIELD)
    
    def is_checkbox_1_selected(self):
        el = self.h.wait_visible(self.CHECKBOX_1)
        return el.get_attribute("checked") == "true"
    
    def is_radio_btn_1_selected(self):
        el = self.h.wait_visible(self.RADIO_BUTTON_1)
        return el.get_attribute("checked") == "true"
        
