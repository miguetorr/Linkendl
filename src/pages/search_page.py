"""
Page Object para la página de búsqueda de trabajos de LinkedIn.
Sigue el principio de Responsabilidad Única (SRP) - solo maneja la búsqueda.
"""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from typing import List, Optional
import time

from .base_page import BasePage
from src.utils.logger import setup_logger

logger = setup_logger()


class SearchPage(BasePage):
    """
    Page Object para la página de búsqueda de trabajos de LinkedIn.
    Encapsula todas las interacciones relacionadas con la búsqueda de trabajos.
    """
    
    # Selectores para elementos de búsqueda
    SEARCH_KEYWORD_INPUT = (By.XPATH, "//input[contains(@placeholder, 'Buscar') or contains(@aria-label, 'Buscar')]")
    SEARCH_BUTTON = (By.XPATH, "//button[contains(@aria-label, 'Buscar') or @type='submit']")
    JOB_CARD = (By.CSS_SELECTOR, "div.job-card-container, li.jobs-search-results__list-item")
    NEXT_PAGE_BUTTON = (By.XPATH, "//button[@aria-label='Siguiente']")
    
    def __init__(self, driver: WebDriver, timeout: int = 10):
        """
        Inicializa la página de búsqueda.
        
        Args:
            driver: Instancia del WebDriver
            timeout: Tiempo de espera
        """
        super().__init__(driver, timeout)
        logger.info("Inicializada página de búsqueda")
    
    def navigate_to_jobs(self, jobs_url: str) -> bool:
        """
        Navega a la página de búsqueda de trabajos.
        
        Args:
            jobs_url: URL de búsqueda de trabajos
            
        Returns:
            True si la navegación fue exitosa
        """
        try:
            logger.info(f"Navegando a búsqueda de trabajos: {jobs_url}")
            self.driver.get(jobs_url)
            self.wait_for_page_load()
            time.sleep(2)  # Espera adicional para que cargue completamente
            return True
        except Exception as e:
            logger.error(f"Error al navegar a la página de trabajos: {e}")
            return False
    
    def search_keyword(self, keyword: str) -> bool:
        """
        Busca trabajos usando una palabra clave.
        
        Args:
            keyword: Palabra clave para buscar
            
        Returns:
            True si la búsqueda fue exitosa
        """
        try:
            logger.info(f"Buscando trabajos con palabra clave: {keyword}")
            
            # Buscamos el campo de búsqueda
            search_input = self.find_element_safe(By.XPATH, "//input[contains(@placeholder, 'Buscar') or contains(@aria-label, 'Buscar') or @id='jobs-search-box-keywords-id']")
            
            if not search_input:
                # Intentamos otro selector común
                search_input = self.find_element_safe(By.CSS_SELECTOR, "input.jobs-search-box__text-input")
            
            if search_input:
                search_input.clear()
                search_input.send_keys(keyword)
                search_input.send_keys(Keys.RETURN)
                logger.info("Búsqueda realizada")
                
                # Esperamos a que carguen los resultados
                time.sleep(3)
                self.wait_for_page_load()
                return True
            else:
                logger.error("No se encontró el campo de búsqueda")
                return False
                
        except Exception as e:
            logger.error(f"Error al realizar la búsqueda: {e}")
            return False
    
    def get_job_links(self) -> List[str]:
        """
        Obtiene todos los enlaces de trabajos de la página actual.
        
        Returns:
            Lista de URLs de trabajos
        """
        job_links = []
        try:
            # Scroll para cargar más trabajos
            self._scroll_to_load_jobs()
            
            # Buscamos todos los elementos de trabajos
            job_elements = self.driver.find_elements(By.CSS_SELECTOR, "a.job-card-container__link, a.job-card-list__title-link")
            
            if not job_elements:
                # Intentamos con otro selector
                job_elements = self.driver.find_elements(By.XPATH, "//a[contains(@href, '/jobs/view/')]")
            
            for element in job_elements:
                href = element.get_attribute('href')
                if href and '/jobs/view/' in href:
                    job_links.append(href)
            
            # Eliminamos duplicados manteniendo el orden
            seen = set()
            unique_links = []
            for link in job_links:
                if link not in seen:
                    seen.add(link)
                    unique_links.append(link)
            
            logger.info(f"Encontrados {len(unique_links)} trabajos únicos")
            return unique_links
            
        except Exception as e:
            logger.error(f"Error al obtener enlaces de trabajos: {e}")
            return []
    
    def _scroll_to_load_jobs(self) -> None:
        """
        Hace scroll para cargar más trabajos (LinkedIn carga trabajos dinámicamente).
        Método privado que encapsula la lógica de scroll.
        """
        try:
            # Scroll múltiples veces para cargar más trabajos
            for _ in range(3):
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(2)
            
            # Scroll hacia arriba
            self.driver.execute_script("window.scrollTo(0, 0);")
            time.sleep(1)
        except Exception as e:
            logger.warning(f"Error al hacer scroll: {e}")
    
    def click_job(self, job_url: str) -> bool:
        """
        Hace click en un trabajo específico para ver sus detalles.
        
        Args:
            job_url: URL del trabajo
            
        Returns:
            True si el click fue exitoso
        """
        try:
            logger.info(f"Abriendo trabajo: {job_url}")
            self.driver.get(job_url)
            self.wait_for_page_load()
            time.sleep(2)
            return True
        except Exception as e:
            logger.error(f"Error al abrir trabajo: {e}")
            return False
    
    def has_next_page(self) -> bool:
        """
        Verifica si hay una página siguiente de resultados.
        
        Returns:
            True si hay página siguiente
        """
        try:
            next_button = self.find_element_safe(*self.NEXT_PAGE_BUTTON, timeout=2)
            if next_button:
                # Verificamos si el botón está habilitado
                return next_button.is_enabled() and "disabled" not in next_button.get_attribute("class")
            return False
        except Exception:
            return False
    
    def go_to_next_page(self) -> bool:
        """
        Navega a la siguiente página de resultados.
        
        Returns:
            True si la navegación fue exitosa
        """
        try:
            if self.has_next_page():
                logger.info("Navegando a la siguiente página")
                return self.click_element(*self.NEXT_PAGE_BUTTON)
            return False
        except Exception as e:
            logger.error(f"Error al navegar a la siguiente página: {e}")
            return False
