# Guía de Uso del CLI (`ai-git`)

La interfaz de línea de comandos (CLI) de `ai-git` está diseñada por el agente **CLI-Designer** para ser intuitiva, ofreciendo retroalimentación visual rica con emojis y resaltado de sintaxis, mientras se mantiene fácilmente integrable a procesos de bash script o CI/CD (usando el flag `--json`).

## Comandos Principales

### 1. `ai-git analyze`

Ejecuta un análisis integral del estado actual del repositorio y proyecto. Llama internamente a los agentes de escaneo (`Project-Scanner`) y descubrimiento para generar un mapa del proyecto.

- **Uso Común:** `ai-git analyze`
- **Opciones Extras:**
  - `--path <ruta>`: Especifica un directorio alternativo al root actual.
  - `--deep`: Desbloquea el análisis profundo de DB (`DB-Impact-Analyzer`) en lugar de solo listar archivos superficialmente.

### 2. `ai-git commit`

Actúa como un asistente interactivo para la creación de commits semánticos (*Conventional Commits*), usando `Commit-Generator` y `Commit-Validator`.

- **Uso Común:** `ai-git commit` (Inicia un TUI interactivo paso a paso)
- **Opciones Extras:**
  - `--auto`: Omite la confirmación manual y comitea directamente si la confianza del Validator es alta.
  - `--context "<texto>"`: Provee instrucciones en lenguaje natural al LLM para entender los cambios complejos. "Añadí login con Auth0 pero aún no valida token".

### 3. `ai-git deploy-check`

Verifica exhaustivamente la seguridad y viabilidad técnica de desplegar la rama actual. Requiere el cruce vital de `Risk-Analyzer` y `Deploy-Advisor`.

- **Uso Común:** `ai-git deploy-check qa` o `ai-git deploy-check prod`
- **Opciones Extras:**
  - `--force`: (Peligroso) Ignora las advertencias no críticas recomendadas por el orquestador y prepara el shell script de salida bajo el riesgo del usuario.

### 4. `ai-git branches`

Abre una visualización y análisis de salud de las ramas locales/remotas orquestado por `Branch-Analyzer`.

- **Uso Común:** `ai-git branches`
- **Opciones Extras:**
  - `--recommend`: Evalúa la falta de convenciones como Prefijos de Flujo (ej: feature/, fix/).
  - `--clean`: Ejecuta un Dry-Run sugiriendo ramas a borrar que ya fueron emergidas.

### 5. `ai-git skill add`

Registra nuevos agentes/plantillas de comportamiento dinámico al sistema principal sin compilar código nuevo usando el manager de Habilidades (`Skill-Manager`).

- **Uso Común:** `ai-git skill add MiNuevoAgente --file my_skill.yaml`

## Consideraciones Generales

- **Salida Estandar:** Todos los comandos por defecto escribirán un `activity_logs.json` silenciosamente al finalizar informando el gasto de LLM (dependiendo del backend de OpenAI/Anthropic/Gemini).
- **Formatos:** Agrega `--json` a casi todos los comandos para que el `System-Orchestrator` suprima gráficos coloridos por terminal retornando puro JSON listo para ser consumido programáticamente.
