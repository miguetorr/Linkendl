# 🤖 Automatización de LinkedIn - Buscador de Trabajos

## 📚 ¿Qué es este proyecto?

Este proyecto es una **automatización** que hace por ti lo siguiente:
1. Se conecta a LinkedIn con tu usuario y contraseña
2. Busca trabajos usando palabras clave que tú definas
3. Extrae información importante de cada trabajo (empresa, salario, si es remoto, etc.)
4. Te muestra todos los resultados de forma organizada
5. Opcionalmente, puede aplicar automáticamente a los trabajos que encuentre

**Piensa en esto como un asistente robot que hace el trabajo pesado de buscar trabajos por ti.**

---

## 🎯 ¿Por qué este proyecto es especial?

Este proyecto está diseñado siguiendo **buenas prácticas profesionales** para que puedas aprender mientras lo usas:

### ✨ Principios SOLID
- **S**ingle Responsibility (Responsabilidad Única): Cada clase hace una sola cosa
- **O**pen/Closed (Abierto/Cerrado): Fácil de extender sin modificar código existente
- **L**iskov Substitution (Sustitución de Liskov): Las clases pueden intercambiarse sin romper el código
- **I**nterface Segregation (Segregación de Interfaces): Interfaces pequeñas y específicas
- **D**ependency Inversion (Inversión de Dependencias): Depende de abstracciones, no de implementaciones concretas

### 🏗️ Patrones de Diseño
- **Page Object Model (POM)**: Cada página web tiene su propia clase
- **Singleton**: Una sola instancia de configuración
- **Facade**: Interfaz simple para operaciones complejas
- **Template Method**: Clase base con métodos comunes

### 📋 Metodologías Ágiles
- Código modular y fácil de mantener
- Separación de responsabilidades
- Fácil de testear y extender

---

## 📁 Estructura del Proyecto

```
proyecto-1/
│
├── config/                    # Configuración del proyecto
│   ├── config.json           # ⚠️ AQUÍ VAN TUS CREDENCIALES
│   └── config.example.json   # Ejemplo de configuración
│
├── src/                       # Código fuente
│   ├── models/               # Modelos de datos (¿qué es un trabajo?)
│   │   └── job_offer.py     # Define cómo es una oferta de trabajo
│   │
│   ├── pages/               # Page Objects (cada página de LinkedIn)
│   │   ├── base_page.py     # Clase base con funciones comunes
│   │   ├── login_page.py    # Página de login
│   │   ├── search_page.py   # Página de búsqueda
│   │   └── job_details_page.py  # Página de detalles del trabajo
│   │
│   ├── services/             # Lógica de negocio
│   │   └── linkedin_automation_service.py  # Orquesta todo el proceso
│   │
│   └── utils/               # Utilidades
│       ├── config_loader.py # Carga la configuración
│       └── logger.py        # Sistema de logs
│
├── results/                  # Aquí se guardan los resultados (se crea automáticamente)
├── logs/                     # Aquí se guardan los logs (se crea automáticamente)
│
├── main.py                   # 🚀 Script principal - EJECUTA ESTE ARCHIVO
├── requirements.txt          # Dependencias del proyecto
└── README.md                 # Este archivo
```

---

## 🚀 Cómo empezar (Paso a Paso)

### Paso 1: Instalar Python
Asegúrate de tener Python 3.8 o superior instalado. Puedes verificar con:
```bash
python --version
```

### Paso 2: Instalar las dependencias
Abre una terminal en la carpeta del proyecto y ejecuta:
```bash
pip install -r requirements.txt
```

Esto instalará:
- **Selenium**: La herramienta que controla el navegador
- **WebDriver Manager**: Gestiona automáticamente el driver de Chrome

### Paso 3: Configurar tus credenciales
1. Abre el archivo `config/config.json`
2. Reemplaza `TU_EMAIL_AQUI` con tu email de LinkedIn
3. Reemplaza `TU_CONTRASEÑA_AQUI` con tu contraseña de LinkedIn
4. Opcionalmente, cambia la palabra clave de búsqueda en `search.keyword`

**Ejemplo:**
```json
{
  "credentials": {
    "email": "miemail@gmail.com",
    "password": "mi_contraseña_segura"
  },
  "search": {
    "keyword": "desarrollador python"
  }
}
```

### Paso 4: Ejecutar el programa
```bash
python main.py
```

¡Y listo! El programa hará todo automáticamente.

---

## 📖 Explicación Detallada de Cada Componente

### 1. **Modelos (`src/models/`)**

**¿Qué es?** Los modelos definen cómo se ven los datos en nuestro programa.

**Ejemplo:** `JobOffer` es como una "plantilla" que dice: "Un trabajo tiene título, empresa, salario, etc."

```python
# Esto es como decir: "Un trabajo tiene estos campos"
job = JobOffer(
    title="Desarrollador Python",
    company="Tech Corp",
    salary="$3,000,000 COP",
    is_remote=True
)
```

**¿Por qué es importante?** Nos permite trabajar con datos de forma organizada y consistente.

---

### 2. **Page Objects (`src/pages/`)**

**¿Qué es?** Cada página de LinkedIn tiene su propia clase. Es como tener un "control remoto" para cada página.

**Ejemplo:**
- `LoginPage`: Controla la página de login
- `SearchPage`: Controla la página de búsqueda
- `JobDetailsPage`: Controla la página de detalles de un trabajo

**¿Por qué es importante?** 
- Si LinkedIn cambia su página, solo modificamos una clase
- Código más limpio y fácil de entender
- Fácil de testear

**Patrón usado:** Page Object Model (POM)

---

### 3. **Servicios (`src/services/`)**

**¿Qué es?** El servicio es como el "director de orquesta". Coordina todas las operaciones.

**Ejemplo:**
```python
automation = LinkedInAutomationService()
automation.login()              # Paso 1: Login
job_urls = automation.search_jobs()  # Paso 2: Buscar
details = automation.get_job_details(job_urls[0])  # Paso 3: Extraer info
```

**¿Por qué es importante?** Separa la lógica de negocio de los detalles técnicos.

**Patrón usado:** Facade (simplifica operaciones complejas)

---

### 4. **Utilidades (`src/utils/`)**

**ConfigLoader:**
- Carga la configuración desde `config.json`
- Usa el patrón **Singleton** (solo una instancia)
- Valida que las credenciales estén configuradas

**Logger:**
- Registra todo lo que hace el programa
- Guarda logs en archivos y muestra en consola
- Útil para depurar problemas

---

## 🎓 Conceptos Explicados de Forma Simple

### ¿Qué es SOLID?

Imagina que estás construyendo una casa:

- **S (Single Responsibility)**: Cada trabajador tiene un solo trabajo (el plomero solo hace plomería)
- **O (Open/Closed)**: Puedes agregar nuevas habitaciones sin modificar las existentes
- **L (Liskov Substitution)**: Puedes reemplazar una puerta por otra sin problemas
- **I (Interface Segregation)**: No necesitas saber todo sobre la casa, solo lo que necesitas
- **D (Dependency Inversion)**: Dependes de planos (abstracciones), no de ladrillos específicos

### ¿Qué es Page Object Model?

Es como tener un "manual de instrucciones" para cada página web:
- En lugar de escribir "busca el botón de login" cada vez, creas una función `click_login()`
- Si LinkedIn cambia su página, solo actualizas el manual (la clase Page Object)

### ¿Qué es un Patrón de Diseño?

Son "recetas probadas" para resolver problemas comunes:
- **Singleton**: Asegura que solo haya una instancia de algo (como la configuración)
- **Facade**: Crea una interfaz simple para algo complejo (como nuestro servicio)
- **Template Method**: Define pasos comunes en una clase base

---

## ⚙️ Configuración Avanzada

### Archivo `config/config.json`

```json
{
  "linkedin": {
    "base_url": "https://co.linkedin.com/",
    "jobs_url": "https://www.linkedin.com/jobs/search/",
    "timeout": 10,              // Tiempo de espera máximo
    "implicit_wait": 5          // Espera implícita entre acciones
  },
  "credentials": {
    "email": "tu_email@ejemplo.com",
    "password": "tu_contraseña"
  },
  "search": {
    "keyword": "desarrollador python",  // Palabra clave de búsqueda
    "location": "Colombia"
  },
  "application": {
    "auto_apply": false,        // ¿Aplicar automáticamente?
    "max_applications": 10      // Máximo de aplicaciones
  },
  "output": {
    "save_to_file": true,       // ¿Guardar resultados en archivo?
    "output_path": "results"    // Carpeta donde guardar
  }
}
```

---

## 🔍 Cómo Funciona el Programa (Flujo Completo)

```
1. INICIO
   ↓
2. Cargar configuración (config.json)
   ↓
3. Validar credenciales
   ↓
4. Abrir navegador (Chrome)
   ↓
5. Ir a LinkedIn y hacer LOGIN
   ↓
6. Navegar a búsqueda de trabajos
   ↓
7. Buscar con palabra clave
   ↓
8. Obtener lista de trabajos encontrados
   ↓
9. Para cada trabajo:
   - Abrir página de detalles
   - Extraer información (empresa, salario, etc.)
   ↓
10. Mostrar resultados en consola
   ↓
11. Guardar resultados en archivo JSON (opcional)
   ↓
12. Aplicar a trabajos (si auto_apply = true)
   ↓
13. Cerrar navegador
   ↓
14. FIN
```

---

## 📝 Ejemplos de Uso

### Ejemplo 1: Búsqueda Simple
```python
from src.services.linkedin_automation_service import LinkedInAutomationService

with LinkedInAutomationService() as automation:
    automation.login()
    jobs = automation.search_jobs("desarrollador python")
    print(f"Encontrados {len(jobs)} trabajos")
```

### Ejemplo 2: Obtener Detalles de un Trabajo
```python
job_url = "https://www.linkedin.com/jobs/view/1234567890"
job_details = automation.get_job_details(job_url)
print(job_details.title)
print(job_details.company)
print(job_details.salary)
```

### Ejemplo 3: Aplicar a un Trabajo
```python
if automation.apply_to_job(job_url):
    print("¡Aplicación exitosa!")
```

---

## 🐛 Solución de Problemas

### Error: "No se encontró el archivo de configuración"
**Solución:** Asegúrate de que existe `config/config.json`. Puedes copiar `config.example.json` y renombrarlo.

### Error: "Las credenciales no están configuradas"
**Solución:** Edita `config/config.json` y agrega tu email y contraseña reales.

### Error: "No se encontraron trabajos"
**Solución:** 
- Verifica tu conexión a internet
- Intenta con otra palabra clave
- LinkedIn puede haber cambiado su estructura (necesitarás actualizar los selectores)

### Error: "ChromeDriver no encontrado"
**Solución:** El `webdriver-manager` debería instalarlo automáticamente. Si no, instala Chrome y ChromeDriver manualmente.

---

## 🔒 Seguridad

⚠️ **IMPORTANTE:**
- **NUNCA** subas `config/config.json` a GitHub (está en `.gitignore`)
- **NUNCA** compartas tus credenciales
- Usa un archivo `.env` o variables de entorno para producción

---

## 📚 Recursos para Aprender Más

### Sobre SOLID:
- [SOLID Principles Explained](https://www.freecodecamp.org/news/solid-principles-explained/)

### Sobre Page Object Model:
- [Selenium Page Object Model](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)

### Sobre Patrones de Diseño:
- [Design Patterns in Python](https://refactoring.guru/design-patterns/python)

---

## 🤝 Contribuir

Si encuentras un error o quieres mejorar algo:
1. Identifica el problema
2. Busca la clase responsable
3. Modifica siguiendo los principios SOLID
4. Prueba tu cambio
5. Documenta lo que hiciste

---

## 📄 Licencia

Este proyecto es educativo. Úsalo responsablemente y respeta los términos de servicio de LinkedIn.

---

## 💡 Próximos Pasos para Mejorar

1. **Agregar filtros avanzados** (experiencia, tipo de trabajo, etc.)
2. **Soporte para múltiples palabras clave**
3. **Exportar a Excel/CSV**
4. **Interfaz gráfica (GUI)**
5. **Notificaciones por email**
6. **Sistema de scoring** (puntuación de trabajos según criterios)

---

## ❓ Preguntas Frecuentes

**P: ¿Es legal automatizar LinkedIn?**
R: Depende de los términos de servicio de LinkedIn. Este proyecto es educativo. Úsalo responsablemente.

**P: ¿Puedo usar esto en producción?**
R: Este es un proyecto de aprendizaje. Para producción, necesitarías agregar manejo de errores más robusto, tests, etc.

**P: ¿Qué pasa si LinkedIn cambia su sitio web?**
R: Necesitarás actualizar los selectores en los Page Objects (`src/pages/`).

**P: ¿Puedo buscar en otros países?**
R: Sí, cambia la URL en `config.json` y ajusta los selectores si es necesario.

---

## 🎉 ¡Feliz Aprendizaje!

Este proyecto está diseñado para que aprendas mientras lo usas. No tengas miedo de explorar el código, hacer cambios y experimentar.

**Recuerda:** La mejor forma de aprender es haciendo. ¡Manos a la obra! 🚀
