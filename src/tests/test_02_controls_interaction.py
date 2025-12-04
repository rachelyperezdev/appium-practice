from pages.controls_page import ControlsPage
from pages.views_page import ViewsPage
from utils.driver import create_driver
from utils.screenshot import take_screenshot
from utils.helpers import MobileHelpers

"""
    Ejercicio 2: Controls Page
    PASOS:
    1. Subir la app
    2. Click en Views + screenshot
    3. Click en controls  + screenshot
    4. Click en Light Theme + screenshot
    5. Escribir texto de prueba
    6. Marcar checkbox
    7. Marcar radio Button + screenshot
"""

def test_control_interaction():
    driver = create_driver()
    vp = ViewsPage(driver)
    cp = ControlsPage(driver)

    # 1. Click on Views
    vp.scroll_down()
    vp.open_option_by_locator(vp.VIEWS_BUTTON)
    take_screenshot(driver, "02_01_views_menu")

    # 2. Click on Controls
    vp.open_option_by_locator(vp.CONTROLS_BUTTON)
    take_screenshot(driver, "02_02_controls_menu")

    # 3. Click on Light Theme
    cp.open_light_theme()
    take_screenshot(driver, "02_03_light_theme")

    # 4. Fill the form
    cp.enter_text()
    cp.tap_checkbox_1()
    cp.tap_radio_btn_1()

    # 5. Validation
    assert cp.get_input_text() == "Hola Mundo!", "❌ The text does not match"
    assert cp.is_checkbox_1_selected(), "❌ The checkbox is not checked"
    assert cp.is_radio_btn_1_selected(), "❌ The radio button is not selected"

    # 6. Take Screenshot
    take_screenshot(driver, "02_04_controls_interacted")

