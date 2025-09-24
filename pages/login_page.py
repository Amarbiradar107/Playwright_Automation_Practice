



class Login_page:
    """Page file for the login page
    contains Locators, method for test cases"""
    USERNAME_INPUT = "//input[@type='text']"
    PASSWORD_INPUT = "//input[@type='password']"
    REMEMBER_ME_CHECKBOX = "//input[@id='flexCheckDefault']"
    LOGIN_BUTTON = "//div[@class='mb-3 d-grid']"
    LOGOUT_LINK = "//a[@href='/logout']"


    def __init__(self,page):
        self.page = page
    def login_positive(self,username,password):
        self.page.locator(self.USERNAME_INPUT).fill(username)
        self.page.locator(self.PASSWORD_INPUT).fill(password)
        self.page.locator(self.REMEMBER_ME_CHECKBOX).check()
        self.page.locator(self.LOGIN_BUTTON).click()