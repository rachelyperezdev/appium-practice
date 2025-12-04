from utils.helpers import MobileHelpers
from appium.webdriver.common.appiumby import AppiumBy


class FieldsPage:
    # ------------------- Locators -------------------
    TEXTFIELDS_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "TextFields")
    FIELD_1 = (AppiumBy.ID, "io.appium.android.apis:id/edit")
    FIELD_2 = (AppiumBy.ID, "io.appium.android.apis:id/edit1")
    FIELD_3 = (AppiumBy.ID, "io.appium.android.apis:id/edit2")
    FIELD_4 = (AppiumBy.XPATH, '(//android.widget.EditText[@resource-id="io.appium.android.apis:id/edit3"])[1]')
    FIELD_5 = (AppiumBy.XPATH, '(//android.widget.EditText[@resource-id="io.appium.android.apis:id/edit3"])[2]')

    # ------------------- Controller -------------------
    def __init__(self, driver):
        self.driver = driver
        self.h = MobileHelpers(driver)

    # ------------------- Navigation -------------------
    def open_textfields(self):
        self.h.click(self.TEXTFIELDS_BUTTON)

    # ------------------- Interaction -------------------
    def fill_form(self, name, lastname, address, phone, id_card):
        self.h.write(self.FIELD_1, name)
        self.h.write(self.FIELD_2, lastname)
        self.h.write(self.FIELD_3, address)
        self.h.write(self.FIELD_4, phone)
        self.h.write(self.FIELD_5, id_card)
