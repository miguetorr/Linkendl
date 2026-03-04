"""
Cargador de configuración desde archivo JSON.
Sigue el principio de Responsabilidad Única (SRP) - solo carga configuración.
Sigue el principio de Inversión de Dependencias (DIP) - depende de abstracciones (archivo).
"""

import json
import os
from pathlib import Path
from typing import Dict, Any


class ConfigLoader:
    """
    Clase responsable de cargar y proporcionar acceso a la configuración.
    Implementa el patrón Singleton para asegurar una sola instancia de configuración.
    """
    
    _instance = None
    _config = None
    
    def __new__(cls):
        """Patrón Singleton - asegura una sola instancia."""
        if cls._instance is None:
            cls._instance = super(ConfigLoader, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Inicializa el cargador de configuración."""
        if self._config is None:
            self._load_config()
    
    def _load_config(self) -> None:
        """
        Carga la configuración desde el archivo config.json.
        Busca el archivo en la carpeta config del proyecto.
        """
        # Obtiene la ruta del proyecto (sube 2 niveles desde src/utils)
        project_root = Path(__file__).parent.parent.parent
        config_path = project_root / "config" / "config.json"
        
        if not config_path.exists():
            raise FileNotFoundError(
                f"No se encontró el archivo de configuración en: {config_path}\n"
                "Por favor, crea el archivo config/config.json"
            )
        
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                self._config = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Error al parsear el archivo de configuración: {e}")
        except Exception as e:
            raise RuntimeError(f"Error al cargar la configuración: {e}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Obtiene un valor de configuración usando notación de puntos.
        Ejemplo: get('linkedin.base_url')
        
        Args:
            key: Clave de configuración (puede usar notación de puntos)
            default: Valor por defecto si no se encuentra la clave
            
        Returns:
            Valor de configuración o default
        """
        keys = key.split('.')
        value = self._config
        
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default
    
    def get_all(self) -> Dict[str, Any]:
        """
        Obtiene toda la configuración.
        
        Returns:
            Diccionario con toda la configuración
        """
        return self._config.copy()
    
    def validate_credentials(self) -> bool:
        """
        Valida que las credenciales estén configuradas.
        
        Returns:
            True si las credenciales están configuradas, False en caso contrario
        """
        email = self.get('credentials.email')
        password = self.get('credentials.password')
        
        return (
            email is not None and 
            email != "TU_EMAIL_AQUI" and 
            password is not None and 
            password != "TU_CONTRASEÑA_AQUI"
        )
