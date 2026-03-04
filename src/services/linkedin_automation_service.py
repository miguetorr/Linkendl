"""
Servicio principal de automatización de LinkedIn.
Orquesta todas las operaciones siguiendo principios SOLID y patrones de diseño.
Implementa el patrón Facade para simplificar la interfaz.
"""

from typing import List, Optional
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.webdriver import WebDriver
from webdriver_manager.chrome import ChromeDriverManager

from src.pages.login_page import LoginPage
from src.pages.search_page import SearchPage
from src.pages.job_details_page import JobDetailsPage
from src.models.job_offer import JobOffer
from src.utils.config_loader import ConfigLoader
from src.utils.logger import setup_logger

logger = setup_logger()


class LinkedInAutomationService:
    """
    Servicio principal que orquesta la automatización de LinkedIn.
    Sigue el principio de Responsabilidad Única (SRP) - solo orquesta la automatización.
    Sigue el principio de Inversión de Dependencias (DIP) - depende de abstracciones (Page Objects).
    Implementa el patrón Facade - simplifica la interfaz compleja.
    """
    
    def __init__(self, config: Optional[ConfigLoader] = None):
        """
        Inicializa el servicio de automatización.
        
        Args:
            config: Instancia de ConfigLoader (opcional, crea una nueva si no se proporciona)
        """
        self.config = config or ConfigLoader()
        self.driver: Optional[WebDriver] = None
        self.login_page: Optional[LoginPage] = None
        self.search_page: Optional[SearchPage] = None
        self.job_details_page: Optional[JobDetailsPage] = None
        
        logger.info("Servicio de automatización inicializado")
    
    def _setup_driver(self) -> bool:
        """
        Configura y crea la instancia del WebDriver.
        Método privado que encapsula la creación del driver.
        
        Returns:
            True si el driver se creó exitosamente
        """
        try:
            logger.info("Configurando WebDriver...")
            
            # Opciones de Chrome
            chrome_options = Options()
            chrome_options.add_argument("--start-maximized")
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            
            # User agent para parecer más humano
            chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
            
            # Crear el servicio y driver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            # Configurar timeouts
            timeout = self.config.get('linkedin.timeout', 10)
            self.driver.implicitly_wait(self.config.get('linkedin.implicit_wait', 5))
            
            # Inicializar Page Objects
            self.login_page = LoginPage(self.driver, timeout)
            self.search_page = SearchPage(self.driver, timeout)
            self.job_details_page = JobDetailsPage(self.driver, timeout)
            
            logger.info("WebDriver configurado exitosamente")
            return True
            
        except Exception as e:
            logger.error(f"Error al configurar WebDriver: {e}")
            return False
    
    def login(self) -> bool:
        """
        Realiza el login en LinkedIn.
        
        Returns:
            True si el login fue exitoso
        """
        try:
            if not self.driver:
                if not self._setup_driver():
                    return False
            
            # Validar credenciales
            if not self.config.validate_credentials():
                logger.error("Las credenciales no están configuradas correctamente")
                logger.error("Por favor, edita el archivo config/config.json con tus credenciales")
                return False
            
            # Obtener credenciales
            email = self.config.get('credentials.email')
            password = self.config.get('credentials.password')
            base_url = self.config.get('linkedin.base_url')
            
            # Navegar y hacer login
            if not self.login_page.navigate_to_login(base_url):
                return False
            
            if not self.login_page.login(email, password):
                logger.error("El login falló. Verifica tus credenciales o si hay un captcha")
                return False
            
            logger.info("Login exitoso")
            return True
            
        except Exception as e:
            logger.error(f"Error durante el login: {e}")
            return False
    
    def search_jobs(self, keyword: Optional[str] = None) -> List[str]:
        """
        Busca trabajos usando una palabra clave.
        
        Args:
            keyword: Palabra clave para buscar (usa la del config si no se proporciona)
            
        Returns:
            Lista de URLs de trabajos encontrados
        """
        try:
            if not self.driver:
                logger.error("El driver no está inicializado. Debes hacer login primero.")
                return []
            
            # Obtener palabra clave
            search_keyword = keyword or self.config.get('search.keyword')
            jobs_url = self.config.get('linkedin.jobs_url')
            
            logger.info(f"Buscando trabajos con palabra clave: {search_keyword}")
            
            # Navegar a búsqueda de trabajos
            if not self.search_page.navigate_to_jobs(jobs_url):
                return []
            
            # Realizar búsqueda
            if not self.search_page.search_keyword(search_keyword):
                return []
            
            # Obtener enlaces de trabajos
            job_links = self.search_page.get_job_links()
            
            logger.info(f"Se encontraron {len(job_links)} trabajos")
            return job_links
            
        except Exception as e:
            logger.error(f"Error al buscar trabajos: {e}")
            return []
    
    def get_job_details(self, job_url: str) -> Optional[JobOffer]:
        """
        Obtiene los detalles de un trabajo específico.
        
        Args:
            job_url: URL del trabajo
            
        Returns:
            Objeto JobOffer con los detalles o None si hay error
        """
        try:
            if not self.driver:
                logger.error("El driver no está inicializado")
                return None
            
            return self.job_details_page.extract_job_info(job_url)
            
        except Exception as e:
            logger.error(f"Error al obtener detalles del trabajo: {e}")
            return None
    
    def get_all_job_details(self, job_urls: List[str]) -> List[JobOffer]:
        """
        Obtiene los detalles de múltiples trabajos.
        
        Args:
            job_urls: Lista de URLs de trabajos
            
        Returns:
            Lista de objetos JobOffer
        """
        job_offers = []
        
        logger.info(f"Extrayendo detalles de {len(job_urls)} trabajos...")
        
        for i, job_url in enumerate(job_urls, 1):
            logger.info(f"Procesando trabajo {i}/{len(job_urls)}")
            job_offer = self.get_job_details(job_url)
            
            if job_offer:
                job_offers.append(job_offer)
            
            # Pequeña pausa para no sobrecargar el servidor
            import time
            time.sleep(1)
        
        logger.info(f"Se extrajeron detalles de {len(job_offers)} trabajos exitosamente")
        return job_offers
    
    def apply_to_job(self, job_url: str) -> bool:
        """
        Aplica a un trabajo específico.
        
        Args:
            job_url: URL del trabajo
            
        Returns:
            True si la aplicación fue exitosa
        """
        try:
            if not self.driver:
                logger.error("El driver no está inicializado")
                return False
            
            # Navegar al trabajo
            if self.job_details_page.driver.current_url != job_url:
                self.job_details_page.driver.get(job_url)
                self.job_details_page.wait_for_page_load()
                import time
                time.sleep(2)
            
            # Intentar aplicar
            return self.job_details_page.apply_to_job()
            
        except Exception as e:
            logger.error(f"Error al aplicar al trabajo: {e}")
            return False
    
    def close(self) -> None:
        """
        Cierra el navegador y limpia los recursos.
        """
        try:
            if self.driver:
                logger.info("Cerrando navegador...")
                self.driver.quit()
                self.driver = None
                logger.info("Navegador cerrado")
        except Exception as e:
            logger.error(f"Error al cerrar el navegador: {e}")
    
    def __enter__(self):
        """Context manager entry - permite usar 'with' statement."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit - asegura que se cierre el navegador."""
        self.close()
