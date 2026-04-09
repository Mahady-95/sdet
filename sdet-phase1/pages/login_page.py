class LoginPage:
    def __init__(self, page):
        self.page = page
    
    def navigate(self):
        self.page.goto("https://demo.guru99.com/V1")

    def login(self, username, password):
        self.page.fill("//input[@name='uid']", username)
        self.page.fill("//input[@name='password']", password)
        self.page.click("//input[@name='btnLogin']")