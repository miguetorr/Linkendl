"""
Clase base para todos los Page Objects.
Sigue el principio de Abierto/Cerrado (OCP) - extensible sin modificar.
Implementa el patrón Template Method.
"""

from abc import ABC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from typing import Optional

from src.utils.logger import setup_logger

logger = setup_logger()


class BasePage(ABC):
    """
    Clase base abstracta que proporciona funcionalidad común para todos los Page Objects.
    Encapsula operaciones comunes de Selenium.
    """
    
    def __init__(self, driver: WebDriver, timeout: int = 10):
        """
        Inicializa la página base.
        
        Args:
            driver: Instancia del WebDriver de Selenium
            timeout: Tiempo de espera por defecto en segundos
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.timeout = timeout
        logger.debug(f"Inicializada página: {self.__class__.__name__}")
    
    def find_element_safe(self, by: str, value: str, timeout: Optional[int] = None) -> Optional[object]:
        """
        Busca un elemento de forma segura, retornando None si no se encuentra.
        
        Args:
            by: Método de búsqueda (id, xpath, css_selector, etc.)
            value: Valor a buscar
            timeout: Tiempo de espera personalizado
            
        Returns:
            WebElement si se encuentra, None en caso contrario
        """
        try:
            wait_time = timeout if timeout is not None else self.timeout
            wait = WebDriverWait(self.driver, wait_time)
            return wait.until(EC.presence_of_element_located((by, value)))
        except TimeoutException:
            logger.debug(f"Elemento no encontrado: {by}={value}")
            return None
        except Exception as e:
            logger.error(f"Error al buscar elemento {by}={value}: {e}")
            return None
    
    def click_element(self, by: str, value: str, timeout: Optional[int] = None) -> bool:
        """
        Hace click en un elemento de forma segura.
        
        Args:
            by: Método de búsqueda
            value: Valor a buscar
            timeout: Tiempo de espera personalizado
            
        Returns:
            True si el click fue exitoso, False en caso contrario
        """
        try:
            element = self.find_element_safe(by, value, timeout)
            if element:
                # Scroll al elemento antes de hacer click
                self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
                wait_time = timeout if timeout is not None else self.timeout
                wait = WebDriverWait(self.driver, wait_time)
                clickable_element = wait.until(EC.element_to_be_clickable((by, value)))
                clickable_element.click()
                logger.debug(f"Click exitoso en: {by}={value}")
                return True
            return False
        except Exception as e:
            logger.error(f"Error al hacer click en {by}={value}: {e}")
            return False
    
    def send_keys_safe(self, by: str, value: str, text: str, timeout: Optional[int] = None) -> bool:
        """
        Envía texto a un campo de forma segura.
        
        Args:
            by: Método de búsqueda
            value: Valor a buscar
            text: Texto a enviar
            timeout: Tiempo de espera personalizado
            
        Returns:
            True si el envío fue exitoso, False en caso contrario
        """
        try:
            element = self.find_element_safe(by, value, timeout)
            if element:
                element.clear()
                element.send_keys(text)
                logger.debug(f"Texto enviado a {by}={value}")
                return True
            return False
        except Exception as e:
            logger.error(f"Error al enviar texto a {by}={value}: {e}")
            return False
    
    def get_text_safe(self, by: str, value: str, timeout: Optional[int] = None) -> Optional[str]:
        """
        Obtiene el texto de un elemento de forma segura.
        
        Args:
            by: Método de búsqueda
            value: Valor a buscar
            timeout: Tiempo de espera personalizado
            
        Returns:
            Texto del elemento o None si no se encuentra
        """
        try:
            element = self.find_element_safe(by, value, timeout)
            if element:
                return element.text.strip()
            return None
        except Exception as e:
            logger.error(f"Error al obtener texto de {by}={value}: {e}")
            return None
    
    def wait_for_page_load(self, timeout: Optional[int] = None) -> bool:
        """
        Espera a que la página cargue completamente.
        
        Args:
            timeout: Tiempo de espera personalizado
            
        Returns:
            True si la página cargó correctamente
        """
        try:
            wait_time = timeout if timeout is not None else self.timeout
            wait = WebDriverWait(self.driver, wait_time)
            wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
            return True
        except TimeoutException:
            logger.warning("Timeout esperando carga de página")
            return False
    
    def get_current_url(self) -> str:
        """Retorna la URL actual."""
        return self.driver.current_url
