from src.utils.driver import create_driver
from src.pages.views_page import ViewsPage
from pytest import mark
from utils.screenshot import take_screenshot

"""
    Ejercicio 1: Views Page
    PASOS:
    1. Subir la APP
    2. Click Views.
    3. Hacer scroll
    4. Validar que el título “Lists” sea visible
    5. Imprimir el texto del título
    6. Tomar screenshot como evidencia.
"""

def test_open_view():
    driver = create_driver()
    vp = ViewsPage(driver)

    # Navigate to Views
    vp.scroll_down()

    # Click on Views
    vp.open_option_by_locator(vp.VIEWS_BUTTON)

    # Navigate to Lists
    vp.scroll_to_option("Lists")

    # Validate List title
    assert vp.is_visible(vp.LIST_TITLE)

    # Print Text Title
    print("Text title: " + vp.get_text(vp.LIST_TITLE))
    
    # Screenshot
    take_screenshot(driver, "01_validate_list")
