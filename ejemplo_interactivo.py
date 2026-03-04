"""
Ejemplo interactivo de cómo usar el servicio de automatización.
Este script muestra diferentes formas de usar el código.
"""

from src.services.linkedin_automation_service import LinkedInAutomationService
from src.utils.config_loader import ConfigLoader
from src.utils.logger import setup_logger

logger = setup_logger()


def ejemplo_basico():
    """
    Ejemplo básico: Login y búsqueda simple.
    """
    print("\n" + "="*60)
    print("EJEMPLO 1: Búsqueda Básica")
    print("="*60)
    
    config = ConfigLoader()
    
    with LinkedInAutomationService(config) as automation:
        # Login
        if automation.login():
            print("✅ Login exitoso")
            
            # Buscar trabajos
            keyword = config.get('search.keyword', 'desarrollador python')
            job_urls = automation.search_jobs(keyword)
            
            print(f"✅ Encontrados {len(job_urls)} trabajos")
            
            # Mostrar primeros 3
            for i, url in enumerate(job_urls[:3], 1):
                print(f"  {i}. {url}")
        else:
            print("❌ Error en el login")


def ejemplo_con_detalles():
    """
    Ejemplo: Obtener detalles de trabajos específicos.
    """
    print("\n" + "="*60)
    print("EJEMPLO 2: Obtener Detalles")
    print("="*60)
    
    config = ConfigLoader()
    
    with LinkedInAutomationService(config) as automation:
        if automation.login():
            # Buscar trabajos
            job_urls = automation.search_jobs()
            
            if job_urls:
                # Obtener detalles del primer trabajo
                print(f"\nExtrayendo detalles del primer trabajo...")
                job_details = automation.get_job_details(job_urls[0])
                
                if job_details:
                    print("\n📋 Detalles del Trabajo:")
                    print(f"  Título: {job_details.title}")
                    print(f"  Empresa: {job_details.company}")
                    print(f"  Ubicación: {job_details.location}")
                    print(f"  Remoto: {job_details.is_remote}")
                    print(f"  Salario: {job_details.salary}")
                    print(f"  URL: {job_details.job_url}")


def ejemplo_aplicar_manual():
    """
    Ejemplo: Aplicar manualmente a trabajos específicos.
    """
    print("\n" + "="*60)
    print("EJEMPLO 3: Aplicar Manualmente")
    print("="*60)
    
    config = ConfigLoader()
    
    with LinkedInAutomationService(config) as automation:
        if automation.login():
            # Buscar trabajos
            job_urls = automation.search_jobs()
            
            if job_urls:
                # Obtener detalles de todos los trabajos
                print(f"\nExtrayendo detalles de {len(job_urls)} trabajos...")
                job_offers = automation.get_all_job_details(job_urls[:5])  # Solo primeros 5
                
                # Mostrar opciones
                print("\n📋 Trabajos encontrados:")
                for i, job in enumerate(job_offers, 1):
                    print(f"\n{i}. {job.title} en {job.company}")
                    print(f"   Remoto: {'Sí' if job.is_remote else 'No' if job.is_remote is False else 'N/A'}")
                    print(f"   Salario: {job.salary or 'No especificado'}")
                
                # Preguntar si quiere aplicar
                respuesta = input("\n¿Quieres aplicar al primer trabajo? (s/n): ")
                if respuesta.lower() == 's':
                    if automation.apply_to_job(job_offers[0].job_url):
                        print("✅ Aplicación iniciada")
                    else:
                        print("❌ No se pudo aplicar")


def ejemplo_personalizado():
    """
    Ejemplo: Búsqueda personalizada con diferentes palabras clave.
    """
    print("\n" + "="*60)
    print("EJEMPLO 4: Búsqueda Personalizada")
    print("="*60)
    
    config = ConfigLoader()
    
    # Lista de palabras clave a buscar
    keywords = [
        "desarrollador python",
        "ingeniero de software",
        "data scientist"
    ]
    
    with LinkedInAutomationService(config) as automation:
        if automation.login():
            all_jobs = []
            
            for keyword in keywords:
                print(f"\n🔍 Buscando: {keyword}")
                job_urls = automation.search_jobs(keyword)
                print(f"   Encontrados: {len(job_urls)} trabajos")
                all_jobs.extend(job_urls)
            
            # Eliminar duplicados
            unique_jobs = list(set(all_jobs))
            print(f"\n✅ Total de trabajos únicos: {len(unique_jobs)}")


def menu_principal():
    """
    Menú interactivo para elegir qué ejemplo ejecutar.
    """
    print("\n" + "="*60)
    print("🤖 AUTOMATIZACIÓN DE LINKEDIN - EJEMPLOS")
    print("="*60)
    print("\nElige un ejemplo para ejecutar:")
    print("1. Búsqueda básica")
    print("2. Obtener detalles de trabajos")
    print("3. Aplicar manualmente")
    print("4. Búsqueda personalizada")
    print("5. Salir")
    
    opcion = input("\nOpción: ")
    
    try:
        if opcion == "1":
            ejemplo_basico()
        elif opcion == "2":
            ejemplo_con_detalles()
        elif opcion == "3":
            ejemplo_aplicar_manual()
        elif opcion == "4":
            ejemplo_personalizado()
        elif opcion == "5":
            print("¡Hasta luego!")
            return
        else:
            print("❌ Opción no válida")
    except Exception as e:
        logger.error(f"Error en el ejemplo: {e}")
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\n⚠️  Proceso interrumpido por el usuario")
    except Exception as e:
        logger.error(f"Error general: {e}")
        print(f"\n❌ Error: {e}")
