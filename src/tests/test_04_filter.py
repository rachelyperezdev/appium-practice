from pages.filter_page import FilterPage
from pages.views_page import ViewsPage
from utils.driver import create_driver
from utils.screenshot import take_screenshot

'''
    Ejercicio 4: Filter Page
    PASOS:
    1. Click en Views + screenshot
    2. Click en Search View + screenshot
    3. Click en Filter + screenshot
    4. Click en el buscador + screenshot
    5. Filtar la palabra burgos + screenshot
    6. Validar que se muestre en pantalla + screenshot
'''

def test_filter_interaction():
    driver = create_driver()
    vp = ViewsPage(driver)
    fp = FilterPage(driver)

    # 1. Open Views Menu
    vp.scroll_down()
    vp.open_option_by_locator(vp.VIEWS_BUTTON)
    take_screenshot(driver, "04_01_views_opened")

    # 2. Open Search View
    vp.scroll_to_option("Search View")
    vp.open_option_by_locator(vp.SEARCH_BUTTON)
    take_screenshot(driver, "04_02_search_views_opened")

    # 3. Click on Filter
    fp.open_filter_view()
    take_screenshot(driver, "04_03_filter_view_opened")

    # 4. Click and search
    fp.type_search("Burgos")
    take_screenshot(driver, "04_04_filter_typing_burgos")

    # 5. Validate result
    result = fp.wait_for_result("Burgos")
    take_screenshot(driver, "04_05_burgos_validated")

    assert result == "Burgos", f"❌ 'Burgos' was not found. Result: {result}"



