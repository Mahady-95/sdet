class LoginPage:
    def open(self):
        print("Login page opened")
class SignupPage:
    def open(self):
        print("Signup Page Opened")
class PageFactory:
    @staticmethod
    def get_page(page_name):
        if page_name == "login":
            return LoginPage()
        elif page_name == "signup":
            return SignupPage()