"""
Page Object para la página de login de LinkedIn.
Sigue el principio de Responsabilidad Única (SRP) - solo maneja el login.
"""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from typing import Optional

from .base_page import BasePage
from src.utils.logger import setup_logger

logger = setup_logger()


class LoginPage(BasePage):
    """
    Page Object para la página de inicio de sesión de LinkedIn.
    Encapsula todas las interacciones relacionadas con el login.
    """
    
    # Selectores CSS/XPath - estos pueden cambiar si LinkedIn actualiza su HTML
    # Por eso los mantenemos centralizados aquí
    EMAIL_INPUT = (By.ID, "session_key")
    PASSWORD_INPUT = (By.ID, "session_password")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit' and contains(text(), 'Iniciar sesión')]")
    LOGIN_BUTTON_ALT = (By.XPATH, "//button[@data-id='sign-in-form__submit-btn']")
    
    def __init__(self, driver: WebDriver, timeout: int = 10):
        """
        Inicializa la página de login.
        
        Args:
            driver: Instancia del WebDriver
            timeout: Tiempo de espera
        """
        super().__init__(driver, timeout)
        logger.info("Inicializada página de login")
    
    def navigate_to_login(self, base_url: str) -> bool:
        """
        Navega a la página de login de LinkedIn.
        
        Args:
            base_url: URL base de LinkedIn
            
        Returns:
            True si la navegación fue exitosa
        """
        try:
            logger.info(f"Navegando a: {base_url}")
            self.driver.get(base_url)
            self.wait_for_page_load()
            return True
        except Exception as e:
            logger.error(f"Error al navegar a la página de login: {e}")
            return False
    
    def enter_email(self, email: str) -> bool:
        """
        Ingresa el email en el campo correspondiente.
        
        Args:
            email: Email del usuario
            
        Returns:
            True si se ingresó correctamente
        """
        # Intentamos con el selector principal primero
        success = self.send_keys_safe(*self.EMAIL_INPUT, email)
        if not success:
            # Intentamos con selector alternativo si existe
            logger.warning("Selector principal de email no funcionó, intentando alternativo")
            success = self.send_keys_safe(By.NAME, "session_key", email)
        
        if success:
            logger.info("Email ingresado correctamente")
        else:
            logger.error("No se pudo ingresar el email")
        
        return success
    
    def enter_password(self, password: str) -> bool:
        """
        Ingresa la contraseña en el campo correspondiente.
        
        Args:
            password: Contraseña del usuario
            
        Returns:
            True si se ingresó correctamente
        """
        success = self.send_keys_safe(*self.PASSWORD_INPUT, password)
        
        if success:
            logger.info("Contraseña ingresada correctamente")
        else:
            logger.error("No se pudo ingresar la contraseña")
        
        return success
    
    def click_login_button(self) -> bool:
        """
        Hace click en el botón de iniciar sesión.
        
        Returns:
            True si el click fue exitoso
        """
        # Intentamos con el selector principal
        success = self.click_element(*self.LOGIN_BUTTON)
        
        if not success:
            # Intentamos con selector alternativo
            logger.debug("Intentando con selector alternativo del botón de login")
            success = self.click_element(*self.LOGIN_BUTTON_ALT)
        
        if success:
            logger.info("Click en botón de login exitoso")
        else:
            logger.error("No se pudo hacer click en el botón de login")
        
        return success
    
    def login(self, email: str, password: str) -> bool:
        """
        Realiza el proceso completo de login.
        
        Args:
            email: Email del usuario
            password: Contraseña del usuario
            
        Returns:
            True si el login fue exitoso
        """
        logger.info("Iniciando proceso de login")
        
        if not self.enter_email(email):
            return False
        
        if not self.enter_password(password):
            return False
        
        if not self.click_login_button():
            return False
        
        # Esperamos a que la página cambie después del login
        import time
        time.sleep(3)  # Espera para que procese el login
        
        # Verificamos si el login fue exitoso verificando si estamos en la página principal
        current_url = self.get_current_url()
        if "feed" in current_url or "linkedin.com/in/" in current_url or "jobs" in current_url:
            logger.info("Login exitoso")
            return True
        else:
            logger.warning("Login puede haber fallado, verificando...")
            # Podría haber un captcha o error
            return False
    
    def is_logged_in(self) -> bool:
        """
        Verifica si el usuario está logueado.
        
        Returns:
            True si está logueado
        """
        current_url = self.get_current_url()
        return "feed" in current_url or "linkedin.com/in/" in current_url or "jobs" in current_url
