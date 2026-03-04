"""
Script principal para ejecutar la automatización de LinkedIn.
Este script orquesta todo el proceso: login, búsqueda, extracción y aplicación.
"""

import json
import sys
from pathlib import Path
from typing import List

from src.services.linkedin_automation_service import LinkedInAutomationService
from src.models.job_offer import JobOffer
from src.utils.config_loader import ConfigLoader
from src.utils.logger import setup_logger

logger = setup_logger()


def save_results(job_offers: List[JobOffer], output_path: str = "results") -> None:
    """
    Guarda los resultados en un archivo JSON.
    
    Args:
        job_offers: Lista de ofertas de trabajo
        output_path: Ruta donde guardar los resultados
    """
    try:
        output_dir = Path(output_path)
        output_dir.mkdir(exist_ok=True)
        
        # Convertir a diccionarios
        results = [job.to_dict() for job in job_offers]
        
        # Guardar como JSON
        output_file = output_dir / "job_offers.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        
        logger.info(f"Resultados guardados en: {output_file}")
        
    except Exception as e:
        logger.error(f"Error al guardar resultados: {e}")


def display_results(job_offers: List[JobOffer]) -> None:
    """
    Muestra los resultados en la consola de forma legible.
    
    Args:
        job_offers: Lista de ofertas de trabajo
    """
    print("\n" + "="*80)
    print(f"RESULTADOS DE BÚSQUEDA - {len(job_offers)} trabajos encontrados")
    print("="*80 + "\n")
    
    for i, job in enumerate(job_offers, 1):
        print(f"\n[{i}] {job.title}")
        print(f"    Empresa: {job.company}")
        print(f"    Ubicación: {job.location or 'No especificada'}")
        print(f"    Remoto: {'Sí' if job.is_remote else 'No' if job.is_remote is False else 'No especificado'}")
        print(f"    Salario: {job.salary or 'No especificado'}")
        print(f"    Horario: {job.work_schedule or 'No especificado'}")
        print(f"    Tipo de aplicación: {job.application_type or 'No especificado'}")
        print(f"    URL: {job.job_url}")
        print("-" * 80)


def main():
    """
    Función principal que ejecuta el flujo completo de automatización.
    """
    try:
        # Cargar configuración
        config = ConfigLoader()
        
        # Validar credenciales antes de empezar
        if not config.validate_credentials():
            print("\n❌ ERROR: Las credenciales no están configuradas correctamente")
            print("Por favor, edita el archivo config/config.json y agrega:")
            print("  - Tu email en 'credentials.email'")
            print("  - Tu contraseña en 'credentials.password'")
            sys.exit(1)
        
        print("\n🚀 Iniciando automatización de LinkedIn...")
        print("="*80)
        
        # Crear servicio de automatización
        with LinkedInAutomationService(config) as automation:
            # 1. Login
            print("\n📝 Paso 1: Iniciando sesión...")
            if not automation.login():
                print("❌ Error: No se pudo iniciar sesión")
                sys.exit(1)
            print("✅ Login exitoso")
            
            # 2. Búsqueda de trabajos
            print("\n🔍 Paso 2: Buscando trabajos...")
            keyword = config.get('search.keyword')
            print(f"   Palabra clave: {keyword}")
            
            job_urls = automation.search_jobs()
            
            if not job_urls:
                print("❌ No se encontraron trabajos")
                sys.exit(1)
            
            print(f"✅ Se encontraron {len(job_urls)} trabajos")
            
            # 3. Extraer detalles
            print("\n📋 Paso 3: Extrayendo detalles de los trabajos...")
            job_offers = automation.get_all_job_details(job_urls)
            
            if not job_offers:
                print("❌ No se pudieron extraer detalles de los trabajos")
                sys.exit(1)
            
            print(f"✅ Se extrajeron detalles de {len(job_offers)} trabajos")
            
            # 4. Mostrar resultados
            display_results(job_offers)
            
            # 5. Guardar resultados
            if config.get('output.save_to_file', True):
                output_path = config.get('output.output_path', 'results')
                save_results(job_offers, output_path)
            
            # 6. Aplicar a trabajos (si está habilitado)
            auto_apply = config.get('application.auto_apply', False)
            if auto_apply:
                print("\n📤 Paso 4: Aplicando a trabajos...")
                max_applications = config.get('application.max_applications', 10)
                
                applied_count = 0
                for job_offer in job_offers[:max_applications]:
                    if automation.apply_to_job(job_offer.job_url):
                        applied_count += 1
                        print(f"✅ Aplicado a: {job_offer.title} en {job_offer.company}")
                        import time
                        time.sleep(2)  # Pausa entre aplicaciones
                    else:
                        print(f"❌ No se pudo aplicar a: {job_offer.title}")
                
                print(f"\n✅ Se aplicó a {applied_count} trabajos")
            else:
                print("\n💡 Tip: Para aplicar automáticamente, configura 'application.auto_apply': true en config.json")
                print("   También puedes aplicar manualmente usando la función apply_to_job()")
            
            print("\n" + "="*80)
            print("✅ Proceso completado exitosamente")
            print("="*80 + "\n")
            
            # Pausa antes de cerrar (para que puedas ver los resultados)
            input("Presiona Enter para cerrar el navegador...")
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Proceso interrumpido por el usuario")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Error en el proceso principal: {e}")
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
