from pages.fields_page import FieldsPage
from pages.views_page import ViewsPage
from utils.driver import create_driver
from utils.screenshot import take_screenshot

'''
    Ejercicio 5: TextFields
    PASOS:
    1. Click en Views + screenshot
    2. Click en TextFields + screenshot
    3. Llenar formulario completo + screenshot
'''

def test_fields_form():
    driver = create_driver()
    vp = ViewsPage(driver)
    fp = FieldsPage(driver)

    # Click on Views
    vp.scroll_down()
    vp.open_option_by_locator(vp.VIEWS_BUTTON)
    take_screenshot(driver, "05_01_views_opened")

    # Click on TextFields
    vp.scroll_to_option("TextFields")
    fp.open_textfields()
    take_screenshot(driver, "05_02_textfields_opened")

    # 3. Fill Form
    fp.fill_form(
        "Rachely Esther", 
        "Pérez Del Villar", 
        "c/6, Lugar X", 
        "829-555-1212", 
        "402-1234567-8")
    take_screenshot(driver, "05_03_textfields_filled")