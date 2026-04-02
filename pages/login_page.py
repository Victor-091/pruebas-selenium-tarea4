from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    """Página de inicio de sesión"""
    
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-btn")
    ERROR_MESSAGE = (By.CLASS_NAME, "flash-error")
    WELCOME_MESSAGE = (By.CLASS_NAME, "welcome-message")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def login(self, username, password):
        """Realiza el inicio de sesión"""
        self.write(self.USERNAME_INPUT, username)
        self.write(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        self.take_screenshot("login_attempt")
    
    def get_error_message(self):
        """Obtiene el mensaje de error"""
        try:
            return self.get_text(self.ERROR_MESSAGE)
        except:
            return ""
    
    def is_login_successful(self):
        """Verifica si el login fue exitoso"""
        try:
            self.find_element(self.WELCOME_MESSAGE)
            return True
        except:
            return False
