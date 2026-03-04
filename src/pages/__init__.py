"""
Page Objects para LinkedIn.
Implementa el patrón Page Object Model (POM) para encapsular la lógica de interacción con páginas web.
"""

from .login_page import LoginPage
from .search_page import SearchPage
from .job_details_page import JobDetailsPage

__all__ = ['LoginPage', 'SearchPage', 'JobDetailsPage']
