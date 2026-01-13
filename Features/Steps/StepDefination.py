from behave import given, when, then
from selenium.webdriver import Chrome


@given('User is on registration Page')
def step_user_on_registration_page(context):
    context.driver = Chrome()
    context.driver.get("https://www.facebook.com/r.php")
    context.driver.maximize_window()


@when('User enters firstname')
def step_user_enters_firstname(context):
    context.driver.find_element(
        "xpath", "(//input[@type='text'])[1]"
    ).send_keys("Ram")


@when('User enters lastname')
def step_user_enters_lastname(context):
    context.driver.find_element(
        "xpath", "(//input[@type='text'])[2]"
    ).send_keys("Magar")


@when('User enters month')
def step_user_enters_month(context):
    context.driver.find_element(
        "name", "birthday_month"
    ).send_keys("Dec")


@when('User enters day')
def step_user_enters_day(context):
    context.driver.find_element(
        "name", "birthday_day"
    ).send_keys("16")


@when('User enters year')
def step_user_enters_year(context):
    context.driver.find_element(
        "name", "birthday_year"
    ).send_keys("2001")


@when('User click gender')
def step_user_click_gender(context):
    context.driver.find_element(
        "xpath", "//input[@value='2']"
    ).click()


@when('User enters email')
def step_user_enters_email(context):
    context.driver.find_element(
        "xpath", "//input[@aria-label='Mobile number or email']").send_keys("rammagar@gmail.com")


@when('User enters password')
def step_user_enters_password(context):
    context.driver.find_element(
        "xpath", "//input[@type='password']"
    ).send_keys("12345678")


@when('User click on Signup button')
def step_user_click_signup(context):
    context.driver.find_element(
        "name", "websubmit"
    ).click()


@then('User should be registered successfully')
def step_user_registered_successfully(context):
    print("User registered successfully")
    context.driver.quit()


@then('User should get duplicate email message')
def step_user_duplicate_email(context):
    assert "already" in context.driver.page_source
    context.driver.quit()
