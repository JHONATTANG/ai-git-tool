# AI Git Deployment Tool (`ai-git`)

[![Versión](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/tu-usuario/deploy-bot)
[![Licencia](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**ai-git** es una herramienta de despliegue basada en Inteligencia Artificial (IA) orientada a la consola. Asiste a los desarrolladores en la gestión de repositorios Git, análisis de riesgos de despliegue, impactos en bases de datos y la automatización de la generación de commits mediante convenciones semánticas.

## 🚀 Características Principales

- **Análisis Multi-Agente:** Un sistema orquestador con más de 12 agentes especializados (desde detección de repositorios hasta validación de seguridad).
- **Commits Automáticos:** Generación inteligente de mensajes de commit siguiendo el formato *Conventional Commits*.
- **Impactos en Base de Datos:** Detección de posibles migraciones o esquemas riesgosos antes de desplegar.
- **Validación de Ramas:** Análisis y sugerencias para estrategias de control de versiones.
- **Habilidades Dinámicas:** Arquitectura extendible de habilidades manejada por `Skill-Manager`.

## 🛠️ Instalación

Asegúrate de tener **Python 3.10+** instalado en tu sistema.

1. Clona el repositorio:
   ```bash
   git clone https://github.com/tu-usuario/deploy-bot.git
   cd deploy-bot
   ```

2. Configura tu entorno virtual e instala las dependencias:
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/Mac:
   source venv/bin/activate

   pip install -r requirements.txt
   ```

3. Exporta tus variables de entorno para los modelos de LLM:
   ```bash
   export OPENAI_API_KEY="tu-api-key"
   # o para otro proveedor soportado
   ```

4. Agrega el CLI a tu ruta o instala como paquete local:
   ```bash
   pip install --editable .
   ```

## 💻 Uso Básico

Una vez instalado, el comando `ai-git` estará disponible globalmente en tu terminal.

### Análisis del Proyecto
```bash
ai-git analyze --deep
```
Realiza una evaluación completa de lenguajes, frameworks e impacto potencial en la base de datos (utilizando el `Project-Scanner` y el `DB-Impact-Analyzer`).

### Generación de Commits
```bash
git add .
ai-git commit --auto --context "Agregado el módulo de bots y migraciones dev a prod"
```
Revisa tus archivos *staged* y crea un commit estandarizado validado por el `Commit-Generator`.

### Evaluación de Despliegues
```bash
ai-git deploy-check prod
```
Aconseja si es seguro mover los últimos cambios a producción considerando el rastreo de configuración por el `Deploy-Advisor`.

## 📚 Documentación Adicional

- [Arquitectura (ARCHITECTURE.md)](ARCHITECTURE.md)
- [Lista de Agentes (AGENTS.md)](AGENTS.md)
- [Flujo de Trabajo (WORKFLOW.md)](WORKFLOW.md)
- [Uso Completo de CLI (CLI_USAGE.md)](CLI_USAGE.md)
- [Gestión de Logs (LOGGING.md)](LOGGING.md)
- [Registro de Habilidades (SKILLS.md)](SKILLS.md)

---
*Documentación autogenerada por Documentation-Generator.*
