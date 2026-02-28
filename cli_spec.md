# Especificación de la Interfaz de Línea de Comandos (CLI)

**Agente**: CLI-Designer
**Rol**: Diseñar interfaz de consola
**Modo de Ejecución**: Secuencial
**Dependencias**: Activity-Logger
**Inputs**: Todos los reportes (ej. `project_structure.json`, `git_status.json`, `db_impact_report.md`, `branch_strategy.md`, `activity_logs.json`, etc.)
**Outputs**: `cli_spec.md`

---

## Comandos Definidos

A continuación se detalla la estructura y el propósito de cada comando en la herramienta `ai-git`.

### 1. `ai-git analyze`
- **Descripción**: Ejecuta un análisis integral del estado actual del repositorio y proyecto. Llama internamente a los agentes de escaneo y descubrimiento para generar un perfil de riesgo y arquitectura.
- **Uso**: `ai-git analyze [opciones]`
- **Opciones Comunes**:
  - `--path <ruta>`: Especifica un directorio de trabajo alternativo.
  - `--deep`: Realiza un rastreo exhaustivo (incluyendo módulos y dependencias complejas de la base de datos).
- **Outputs Asociados**: Muestra un resumen en consola basado en `project_structure.json` y `db_impact_report.md`.

### 2. `ai-git commit`
- **Descripción**: Actúa como un asistente interactivo para la creación de commits. Analiza los archivos preparados (staged) y utiliza el generador/validador de commits para asegurar el estándar Conventional Commits.
- **Uso**: `ai-git commit [opciones]`
- **Opciones Comunes**:
  - `--auto`: Genera y aplica automáticamente el commit sin solicitar revisión del usuario.
  - `--context "<mensaje>"`: Proveer contexto adicional en lenguaje natural para que la IA deduzca mejor la intención.
- **Outputs Asociados**: Genera un nuevo commit en el repositorio y escribe en `validated_commit.json`.

### 3. `ai-git deploy-check`
- **Descripción**: Verifica la seguridad y viabilidad de desplegar el código actual en el entorno destino especificado. Funciona a través de la combinación del Risk-Analyzer y el Deploy-Advisor.
- **Uso**: `ai-git deploy-check <entorno> [opciones]`
- **Argumentos**:
  - `<entorno>`: El entorno de destino (ej. `dev`, `qa`, `prod`).
- **Opciones Comunes**:
  - `--force`: Ignorar advertencias de severidad mediana/baja.
- **Outputs Asociados**: Muestra un reporte basado en el riesgo de despliegue sugerido.

### 4. `ai-git branches`
- **Descripción**: Inspecciona el árbol git, la estrategia de ramificación actual y alerta al usuario sobre discrepancias con de los modelos estándar reconocidos (como GitFlow o Trunk-based).
- **Uso**: `ai-git branches [opciones]`
- **Opciones Comunes**:
  - `--recommend`: Forzar al agente a explicar por qué se debe o no aplicar una estrategia específica.
  - `--clean`: Identificar ramas lejanas (stale) que podrían ser eliminadas de forma segura.
- **Outputs Asociados**: Despliega un árbol visual o recomendaciones basadas en `branch_strategy.md`.

### 5. `ai-git skill add`
- **Descripción**: Registra una nueva habilidad o capacidad de IA en el orquestador principal del sistema, haciéndolo extensible para integraciones a futuro.
- **Uso**: `ai-git skill add <skill_name> [opciones]`
- **Argumentos**:
  - `<skill_name>`: Nombre de la nueva macro o habilidad a inicializar.
- **Opciones Comunes**:
  - `--file <ruta>`: Configuración YAML o JSON con la definición estática del skill.
  - `--prompt "<instrucciones>"`: Prompt base personalizado para la habilidad.

---

## Consideraciones Generales y Secuencialidad
- **Auditoría**: Dado que este agente depende de `Activity-Logger`, cada ejecución de cualquier comando `ai-git *` invocará un guardado de telemetría y metadatos sobre quién, qué y cuándo se ejecutó el proceso en los archivos de log correspondientes.
- **Formatos de Salida**: Por defecto, la CLI responderá en la salida estándar (STDOUT) con mensajes formateados, emojis y resaltado de sintaxis, pudiendo configurarse con una flag global `--json` para ser consumida automáticamente en flujos CI/CD.
