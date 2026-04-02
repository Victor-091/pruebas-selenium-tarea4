from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class CRUDPage(BasePage):
    
    CREATE_BUTTON = (By.ID, "create-btn")
    EDIT_BUTTON = (By.ID, "edit-btn")
    DELETE_BUTTON = (By.ID, "delete-btn")
    SAVE_BUTTON = (By.ID, "save-btn")
    
    NOMBRE_INPUT = (By.ID, "nombre")
    DESCRIPCION_INPUT = (By.ID, "descripcion")
    
    ITEMS_LIST = (By.CLASS_NAME, "item")
    ITEM_TITLE = (By.CLASS_NAME, "item-title")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "flash-success")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def crear_registro(self, nombre, descripcion):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(self.CREATE_BUTTON)
            ).click()
            self.take_screenshot("before_create")
            
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.NOMBRE_INPUT)
            )
            self.write(self.NOMBRE_INPUT, nombre)
            self.write(self.DESCRIPCION_INPUT, descripcion)
            self.take_screenshot("filled_create_form")
            
            self.click(self.SAVE_BUTTON)
            self.take_screenshot("after_create")
            return True
        except Exception as e:
            print(f"Error en crear_registro: {e}")
            return False
    
    def leer_registros(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "table"))
            )
            
            items = self.driver.find_elements(*self.ITEMS_LIST)
            registros = []
            for item in items:
                try:
                    titulo = item.find_element(*self.ITEM_TITLE).text
                    registros.append(titulo)
                except:
                    pass
            
            self.take_screenshot("read_records")
            return registros
        except Exception as e:
            print(f"Error en leer_registros: {e}")
            return []
    
    def actualizar_registro(self, nombre_actual, nombre_nuevo, descripcion_nueva):
        try:
            items = self.driver.find_elements(*self.ITEMS_LIST)
            for item in items:
                if nombre_actual in item.text:
                    item.find_element(By.ID, "edit-btn").click()
                    break
            
            self.take_screenshot("before_update")
            
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.NOMBRE_INPUT)
            )
            
            self.write(self.NOMBRE_INPUT, nombre_nuevo)
            self.write(self.DESCRIPCION_INPUT, descripcion_nueva)
            self.take_screenshot("filled_update_form")
            
            self.click(self.SAVE_BUTTON)
            self.take_screenshot("after_update")
            return True
        except Exception as e:
            print(f"Error en actualizar_registro: {e}")
            return False
    
    def eliminar_registro(self, nombre):
        """Eliminar un registro"""
        try:
            items = self.driver.find_elements(*self.ITEMS_LIST)
            for item in items:
                if nombre in item.text:
                    delete_btn = item.find_element(By.ID, "delete-btn")
                    delete_btn.click()
                    break
            
            self.take_screenshot("before_delete")
            
            try:
                WebDriverWait(self.driver, 3).until(EC.alert_is_present())
                alert = self.driver.switch_to.alert
                alert.accept()
                print("✅ Alerta aceptada")
            except:
                print("⚠️ No apareció alerta, continuando...")
            
            import time
            time.sleep(1)
            
            self.take_screenshot("after_delete")
            self.driver.refresh()
            
            return True
        except Exception as e:
            print(f"Error en eliminar_registro: {e}")
            return False
    
    def get_success_message(self):
        try:
            return self.get_text(self.SUCCESS_MESSAGE)
        except:
            return ""
        # ... código ...