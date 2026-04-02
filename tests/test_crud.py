import pytest
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.crud_page import CRUDPage
import time

class TestCRUD:
    """Pruebas para operaciones CRUD"""
    
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup: Realizar login antes de cada prueba"""
        login_page = LoginPage(driver)
        login_page.login("admin", "admin123")
        driver.get("http://localhost:5000/dashboard")
        self.crud_page = CRUDPage(driver)
        time.sleep(1)
    
    def test_crear_registro(self, driver):
        """HU-03: Crear un nuevo registro"""
        nombre = "Item de prueba"
        descripcion = "Esta es una descripción de prueba"
        
        self.crud_page.crear_registro(nombre, descripcion)
        time.sleep(1)
        
        driver.get("http://localhost:5000/dashboard")
        registros = self.crud_page.leer_registros()
        assert nombre in registros, f"El registro '{nombre}' debería existir"
        self.crud_page.take_screenshot("test_crear_registro")
    
    def test_leer_registros(self, driver):
        """HU-04: Visualizar lista de registros"""
        registros = self.crud_page.leer_registros()
        assert isinstance(registros, list), "Debería devolver una lista"
        self.crud_page.take_screenshot("test_leer_registros")
    
    def test_actualizar_registro(self, driver):
        """HU-05: Actualizar un registro existente"""
        nombre_original = "Item para actualizar"
        nombre_actualizado = "Item actualizado"
        
        self.crud_page.crear_registro(nombre_original, "Descripción original")
        time.sleep(1)
        
        driver.get("http://localhost:5000/dashboard")
        time.sleep(1)
        
        self.crud_page.actualizar_registro(nombre_original, nombre_actualizado, "Descripción modificada")
        time.sleep(1)
        
        driver.get("http://localhost:5000/dashboard")
        registros = self.crud_page.leer_registros()
        assert nombre_actualizado in registros, "El registro actualizado debería existir"
        self.crud_page.take_screenshot("test_actualizar_registro")
    
    def test_eliminar_registro(self, driver):
        """HU-06: Eliminar un registro"""
        nombre = "Item para eliminar"
        
        # Crear el registro
        self.crud_page.crear_registro(nombre, "Descripción a eliminar")
        time.sleep(1)
        
        # Volver al dashboard
        driver.get("http://localhost:5000/dashboard")
        time.sleep(1)
        
        # Verificar que existe antes de eliminar
        registros_antes = self.crud_page.leer_registros()
        print(f"📋 Registros antes: {registros_antes}")
        assert nombre in registros_antes, f"El registro '{nombre}' debería existir antes de eliminar"
        
        # Eliminar el registro
        self.crud_page.eliminar_registro(nombre)
        print(f"🗑️ Eliminando: {nombre}")
        time.sleep(2)
        
        # Volver al dashboard para ver cambios
        driver.get("http://localhost:5000/dashboard")
        time.sleep(1)
        
        # Verificar que fue eliminado
        registros_despues = self.crud_page.leer_registros()
        print(f"📋 Registros después: {registros_despues}")
        assert nombre not in registros_despues, f"El registro '{nombre}' no debería existir después de eliminar"
        
        self.crud_page.take_screenshot("test_eliminar_registro")
        print("✅ Prueba de eliminación completada")