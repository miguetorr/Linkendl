"""
Modelo de datos para representar una oferta de trabajo.
Sigue el principio de Responsabilidad Única (SRP) - solo representa datos de una oferta.
"""

from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class JobOffer:
    """
    Modelo inmutable que representa una oferta de trabajo de LinkedIn.
    
    Atributos:
        title: Título del trabajo
        company: Nombre de la empresa
        description: Descripción del trabajo
        salary: Salario (si está disponible)
        location: Ubicación del trabajo
        is_remote: Si es trabajo remoto
        work_schedule: Horario de trabajo (tiempo completo, medio tiempo, etc.)
        application_type: Tipo de postulación (Easy Apply, aplicación externa, etc.)
        job_url: URL de la oferta
        posted_date: Fecha de publicación
    """
    title: str
    company: str
    description: str
    salary: Optional[str] = None
    location: Optional[str] = None
    is_remote: Optional[bool] = None
    work_schedule: Optional[str] = None
    application_type: Optional[str] = None
    job_url: Optional[str] = None
    posted_date: Optional[str] = None
    
    def to_dict(self) -> dict:
        """
        Convierte el objeto a un diccionario para facilitar la serialización.
        Sigue el principio Abierto/Cerrado - extensible sin modificar.
        """
        return {
            'title': self.title,
            'company': self.company,
            'description': self.description,
            'salary': self.salary,
            'location': self.location,
            'is_remote': self.is_remote,
            'work_schedule': self.work_schedule,
            'application_type': self.application_type,
            'job_url': self.job_url,
            'posted_date': self.posted_date
        }
    
    def __str__(self) -> str:
        """Representación legible del objeto."""
        remote_text = "Remoto" if self.is_remote else "Presencial" if self.is_remote is False else "No especificado"
        return f"""
        Título: {self.title}
        Empresa: {self.company}
        Ubicación: {self.location or 'No especificada'}
        Remoto: {remote_text}
        Salario: {self.salary or 'No especificado'}
        Horario: {self.work_schedule or 'No especificado'}
        Tipo de postulación: {self.application_type or 'No especificado'}
        URL: {self.job_url or 'No disponible'}
        """
