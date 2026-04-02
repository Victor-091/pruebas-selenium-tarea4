import pytest
from pages.login_page import LoginPage

class TestLogin:
    """Pruebas para la historia de usuario: Inicio de sesión"""
    
    def test_login_exitoso(self, driver):
        """
        HU-01: Inicio de sesión exitoso
        """
        login_page = LoginPage(driver)
        login_page.login("admin", "admin123")
        
        assert login_page.is_login_successful(), "El inicio de sesión debería ser exitoso"
        login_page.take_screenshot("test_login_exitoso")
    
    def test_login_fallido_credenciales_incorrectas(self, driver):
        """
        HU-02: Inicio de sesión fallido con credenciales incorrectas
        """
        login_page = LoginPage(driver)
        login_page.login("usuario_invalido", "contraseña_invalida")
        
        error_message = login_page.get_error_message()
        assert error_message != "", "Debería mostrarse un mensaje de error"
        login_page.take_screenshot("test_login_fallido")
