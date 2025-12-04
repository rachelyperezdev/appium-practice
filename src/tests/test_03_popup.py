from pages.popup_page import PopupPage
from pages.views_page import ViewsPage
from utils.driver import create_driver
from utils.screenshot import take_screenshot

'''
    Ejercicio 3: Popup Menu
    PASOS:
    1. Click en Views  + screenshot
    2. Click en Popup Menu + screenshot
    3. Click en Make a Popup! 
    4. Click en opción "Add"
    5. Validar mensaje Toast: "Clicked popup menu item Add"
'''

def test_popup_interaction():
    driver = create_driver()
    vp = ViewsPage(driver)
    pp = PopupPage(driver)

     # 1. Open Views Menu
    vp.scroll_down()
    vp.open_option_by_locator(vp.VIEWS_BUTTON)
    take_screenshot(driver, "03_01_views_opened")

    # 2. Open Popup Menu
    vp.scroll_down()
    vp.open_option_by_locator(vp.POPUP_MENU)
    take_screenshot(driver, "03_02_open_popup_menu")

    # 3. Open 'Make a Popup!' button
    pp.tap_make_a_popup()

    # 4. Select option 'Add'
    pp.select_option("Add")

    # 5. Validate toast 'Clicked popup menu item Add'
    toast_text = pp.wait_for_add_toast()

    assert toast_text == "Clicked popup menu item Add", \
        f"❌ Invalid toast. Received: {toast_text}"
    
    # Screenshot
    take_screenshot(driver, "03_03_add_popup_validated")