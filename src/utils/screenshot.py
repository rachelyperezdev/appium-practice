import os
from datetime import datetime

def take_screenshot(driver, name):
    # Crear carpeta si no existe
    os.makedirs("screenshots/capture", exist_ok=True)

    # Formato: validate_List_2025-01-19_23-40-12.png
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"{name}_{timestamp}.png"

    path = os.path.join("screenshots/capture", filename)

    driver.save_screenshot(path)
    return path
