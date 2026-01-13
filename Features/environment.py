from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def before_scenario(context, scenario):
    service = Service(ChromeDriverManager().install())
    context.driver = Chrome(service=service)

def after_scenario(context, scenario):
    if hasattr(context, 'driver'):
        context.driver.quit()


