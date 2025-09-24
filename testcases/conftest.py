import playwright
import pytest

from pages.login_page import Login_page
from utilites.read_excel import Utils

testdata= Utils.read_data_from_excel("testdata/usercradentials.xlsx", "Cradentials")
@pytest.fixture(scope="function",params=testdata)
def setup(request, playwright):
    """Configuration for setup and teardown """
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    username, password = request.param
    page.goto("https://optimahp-qa.kellton.net/login")
    login = Login_page(page)
    login.login_positive(username,password)
    yield page
    page.close()





