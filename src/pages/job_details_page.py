"""
Page Object para la página de detalles de un trabajo en LinkedIn.
Sigue el principio de Responsabilidad Única (SRP) - solo maneja los detalles del trabajo.
"""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from typing import Optional

from .base_page import BasePage
from src.models.job_offer import JobOffer
from src.utils.logger import setup_logger

logger = setup_logger()


class JobDetailsPage(BasePage):
    """
    Page Object para la página de detalles de un trabajo.
    Encapsula la extracción de información de una oferta de trabajo.
    """
    
    # Selectores para extraer información
    TITLE_SELECTOR = (By.CSS_SELECTOR, "h1.job-details-jobs-unified-top-card__job-title, h1.t-24")
    COMPANY_SELECTOR = (By.CSS_SELECTOR, "a.job-details-jobs-unified-top-card__company-name, a.t-black--light")
    DESCRIPTION_SELECTOR = (By.CSS_SELECTOR, "div.jobs-description-content__text, div.description__text")
    SALARY_SELECTOR = (By.XPATH, "//span[contains(text(), '$') or contains(text(), 'Salario')]")
    LOCATION_SELECTOR = (By.CSS_SELECTOR, "span.job-details-jobs-unified-top-card__bullet, span.t-black--light")
    REMOTE_INDICATOR = (By.XPATH, "//span[contains(text(), 'Remoto') or contains(text(), 'Remote')]")
    WORK_SCHEDULE_SELECTOR = (By.XPATH, "//span[contains(text(), 'Tiempo completo') or contains(text(), 'Medio tiempo') or contains(text(), 'Full-time') or contains(text(), 'Part-time')]")
    EASY_APPLY_BUTTON = (By.XPATH, "//button[contains(@aria-label, 'Easy Apply') or contains(text(), 'Solicitar')]")
    APPLY_BUTTON = (By.XPATH, "//button[contains(@aria-label, 'Solicitar') or contains(text(), 'Solicitar')]")
    
    def __init__(self, driver: WebDriver, timeout: int = 10):
        """
        Inicializa la página de detalles.
        
        Args:
            driver: Instancia del WebDriver
            timeout: Tiempo de espera
        """
        super().__init__(driver, timeout)
        logger.info("Inicializada página de detalles de trabajo")
    
    def extract_job_info(self, job_url: str) -> Optional[JobOffer]:
        """
        Extrae toda la información de un trabajo.
        
        Args:
            job_url: URL del trabajo
            
        Returns:
            Objeto JobOffer con la información extraída o None si hay error
        """
        try:
            logger.info(f"Extrayendo información del trabajo: {job_url}")
            
            # Navegamos a la URL si no estamos ya ahí
            if self.get_current_url() != job_url:
                self.driver.get(job_url)
                self.wait_for_page_load()
                import time
                time.sleep(2)  # Espera para que cargue el contenido
            
            # Extraemos cada campo
            title = self._extract_title()
            company = self._extract_company()
            description = self._extract_description()
            salary = self._extract_salary()
            location = self._extract_location()
            is_remote = self._extract_remote_status()
            work_schedule = self._extract_work_schedule()
            application_type = self._extract_application_type()
            
            # Creamos el objeto JobOffer
            job_offer = JobOffer(
                title=title or "No especificado",
                company=company or "No especificado",
                description=description or "No disponible",
                salary=salary,
                location=location,
                is_remote=is_remote,
                work_schedule=work_schedule,
                application_type=application_type,
                job_url=job_url,
                posted_date=None  # Podríamos extraer esto también si es necesario
            )
            
            logger.info(f"Información extraída exitosamente: {title} en {company}")
            return job_offer
            
        except Exception as e:
            logger.error(f"Error al extraer información del trabajo: {e}")
            return None
    
    def _extract_title(self) -> Optional[str]:
        """Extrae el título del trabajo."""
        title = self.get_text_safe(*self.TITLE_SELECTOR)
        if not title:
            # Intentamos con otro selector
            title = self.get_text_safe(By.TAG_NAME, "h1")
        return title
    
    def _extract_company(self) -> Optional[str]:
        """Extrae el nombre de la empresa."""
        company = self.get_text_safe(*self.COMPANY_SELECTOR)
        if not company:
            # Intentamos con otro selector
            company = self.get_text_safe(By.XPATH, "//a[contains(@href, '/company/')]")
        return company
    
    def _extract_description(self) -> Optional[str]:
        """Extrae la descripción del trabajo."""
        description = self.get_text_safe(*self.DESCRIPTION_SELECTOR)
        if not description:
            # Intentamos con otro selector común
            description = self.get_text_safe(By.CSS_SELECTOR, "div.jobs-box__html-content")
        return description
    
    def _extract_salary(self) -> Optional[str]:
        """Extrae el salario si está disponible."""
        # Buscamos texto que contenga símbolos de moneda o la palabra "salario"
        salary_text = self.get_text_safe(*self.SALARY_SELECTOR)
        if not salary_text:
            # Buscamos en diferentes lugares comunes
            salary_elements = self.driver.find_elements(By.XPATH, "//*[contains(text(), '$') or contains(text(), 'COP') or contains(text(), 'Salario')]")
            if salary_elements:
                salary_text = salary_elements[0].text
        return salary_text
    
    def _extract_location(self) -> Optional[str]:
        """Extrae la ubicación del trabajo."""
        location = self.get_text_safe(*self.LOCATION_SELECTOR)
        if not location:
            # Intentamos con otro selector
            location = self.get_text_safe(By.XPATH, "//span[contains(@class, 'job-details') and contains(@class, 'location')]")
        return location
    
    def _extract_remote_status(self) -> Optional[bool]:
        """Extrae si el trabajo es remoto."""
        remote_text = self.get_text_safe(*self.REMOTE_INDICATOR)
        if remote_text:
            return True
        
        # Buscamos en el texto de la página
        page_text = self.driver.page_source.lower()
        if "remoto" in page_text or "remote" in page_text:
            return True
        elif "presencial" in page_text or "on-site" in page_text:
            return False
        
        return None
    
    def _extract_work_schedule(self) -> Optional[str]:
        """Extrae el horario de trabajo."""
        schedule = self.get_text_safe(*self.WORK_SCHEDULE_SELECTOR)
        if not schedule:
            # Buscamos en diferentes formatos
            schedule_elements = self.driver.find_elements(By.XPATH, "//*[contains(text(), 'Tiempo completo') or contains(text(), 'Medio tiempo') or contains(text(), 'Full-time') or contains(text(), 'Part-time')]")
            if schedule_elements:
                schedule = schedule_elements[0].text
        return schedule
    
    def _extract_application_type(self) -> Optional[str]:
        """Extrae el tipo de aplicación (Easy Apply, aplicación externa, etc.)."""
        easy_apply = self.find_element_safe(*self.EASY_APPLY_BUTTON, timeout=2)
        if easy_apply:
            return "Easy Apply"
        
        apply_button = self.find_element_safe(*self.APPLY_BUTTON, timeout=2)
        if apply_button:
            return "Aplicación Externa"
        
        return "No especificado"
    
    def apply_to_job(self) -> bool:
        """
        Intenta aplicar al trabajo.
        
        Returns:
            True si la aplicación fue iniciada exitosamente
        """
        try:
            logger.info("Intentando aplicar al trabajo")
            
            # Buscamos el botón de Easy Apply primero
            easy_apply_button = self.find_element_safe(*self.EASY_APPLY_BUTTON, timeout=3)
            if easy_apply_button:
                if self.click_element(*self.EASY_APPLY_BUTTON):
                    logger.info("Click en Easy Apply exitoso")
                    return True
            
            # Si no hay Easy Apply, buscamos botón de aplicación normal
            apply_button = self.find_element_safe(*self.APPLY_BUTTON, timeout=3)
            if apply_button:
                if self.click_element(*self.APPLY_BUTTON):
                    logger.info("Click en botón de aplicación exitoso")
                    return True
            
            logger.warning("No se encontró botón de aplicación")
            return False
            
        except Exception as e:
            logger.error(f"Error al aplicar al trabajo: {e}")
            return False
