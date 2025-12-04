from appium import webdriver
from appium.options.android import UiAutomator2Options

def create_driver():
    print("✅ Iniciando Appium con APK ApiDemos...")

    options = UiAutomator2Options()

    options.set_capability("platformName", "Android")
    options.set_capability("appium:platformVersion", "12")
    options.set_capability("appium:deviceName", "")
    options.set_capability("appium:automationName", "UiAutomator2")
    options.set_capability("appium:noReset", False)
    options.set_capability("appium:app", r"C:\test-apk\ApiDemos-debug 1.apk")
    options.set_capability("appium:appWaitActivity", "io.appium.android.apis.*")

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    return driver


