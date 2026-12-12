from playwright.sync_api import Page


class LoginPage:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.username = page.get_by_label("Username")
        self.password = page.get_by_label("Password")
        self.sign_in_button = page.get_by_role("button",name="Sign in")
    
    def open(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/Account/Login")
    
    def submit(self,username: str,password: str) -> None:
        self.username.fill(username)
        self.password.fill(password)
        self.sign_in_button.click()