# Catálogo de Agentes

El sistema `ai-git` está potenciado por una orquesta de agentes con responsabilidades estáticas, de modo que cada uno tiene un rol (System Prompt) único. A continuación, se detalla el listado de cada agente en el conjunto.

## 1. System-Orchestrator
- **Rol**: Liderar el flujo del sistema. Determinar la secuencia y concurrencia de pasos lógicos (Paralelo vs Secuencial).
- **Input**: Comando del CLI primario.
- **Output**: Plan maestro orquestado.

## 2. Project-Scanner
- **Rol**: Analizar la estructura en búsqueda de lenguajes, frameworks y archivos críticos (frontend vs backend). Detecta aunque no haya Git activo.
- **Reporte**: `project_structure.json`, `summary.md`.

## 3. Git-Detector
- **Rol**: Evaluar el estado puro del repositorio Git (.git). Si no existe no arroja errores e informa el estado no inicializado.
- **Reporte**: `git_status.json`.

## 4. Git-Init-Advisor
- **Rol**: Construir un plan de inicio y `gitignore` si el proyecto es una hoja en blanco según el `Git-Detector`.
- **Reporte**: `git_init_plan.md`.

## 5. Branch-Analyzer (Branch Intelligence)
- **Rol**: Identificar la estrategia de ramas actual (`main`, `develop`, `feature/*`, `hotfix/*`) y proveer recomendaciones.
- **Reporte**: `branch_strategy.md`.

## 6. DB-Impact-Analyzer
- **Rol**: Descubrir migraciones de base de datos en la historia reciente para documentar cambios y riesgos entre los schemas.
- **Reporte**: `db_impact_report.md`.

## 7. Commit-Generator
- **Rol**: Recopilar los *diffs* del proyecto y compilar mensajes de commit bajo la regla "Conventional Commits" en Español o el idioma configurado.
- **Reporte**: `commit_suggestions.json`.

## 8. Conventional Commit Validator
- **Rol**: Auditar el resultado de Commit-Generator para evitar violaciones de tipos permitidos (`feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `perf`, `ci`, `build`).
- **Reporte**: `validated_commit.json`.

## 9. Risk-Analyzer
- **Rol**: Ponderar qué impacto tiene un commit aprobado sobre el `deploy-prod` determinando si hay alto o bajo riesgo de regresiones.
- **Reporte**: Alertas dentro del CLI UI (Nivel de Gravedad/Severidad).

## 10. Deploy-Advisor
- **Rol**: Estudiar la salida del Risk-Analyzer y los metadatos y emitir recomendaciones ejecutables de como lanzar la rama.
- **Reporte**: Aprobación / Denegación local del Deployment.

## 11. Activity-Logger
- **Rol**: Mantener la huella forense del orquestador, grabando comandos recibidos e IA triggers del sistema.
- **Reporte**: `activity_logs.json`.

## 12. CLI-Designer
- **Rol**: Estandarizar la definición y ruteo de comandos. Proporciona la interfaz interactiva.
- **Reporte**: `cli_spec.md`.

## 13. Skill-Manager
- **Rol**: Manejo de extensiones en lenguaje natural para la herramienta. Aumenta las habilidades de pre-procesamiento de la inteligencia.
- **Reporte**: Alta y Baja de archivos YAML en el sistema interno de módulos.

## 14. Security-Architect
- **Rol**: Proveer directrices continuas para mantener a salvo contraseñas de API keys o credenciales que podrían intentar comitearse accidentalmente.

## 15. Documentation-Generator
- **Rol**: Centralizar los outputs y reportes de todos los otros agentes generando la documentación `.md` consolidada e inteligible.
- **Reporte**: Todos los `.md` documentales de este directorio.
