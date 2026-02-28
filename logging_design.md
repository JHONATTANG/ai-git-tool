# Diseño del Logging Agent (Activity-Logger)

## 1. Información General
- **AGENT_NAME**: Activity-Logger
- **ROLE**: Crear sistema de auditoría
- **DEPENDENCIES**: Deploy-Advisor
- **EXECUTION_MODE**: Sequential

## 2. Objetivo
Diseñar logs estructurados y auditables para rastrear los diferentes eventos del ciclo de vida y uso de herramientas git/deploy asistidos por IA. Se registrarán las siguientes operaciones clave:
- `commit sugerido`
- `push`
- `pull`
- `cherry-pick`
- `branch change`
- `deploy`

## 3. Entradas y Salidas
- **INPUTS**: Resultados y metadatos de todos los agentes que se ejecutan en el sistema (ej. System-Orchestrator, Commit-Generator, Deploy-Advisor).
- **OUTPUTS**: 
  - `logging_design.md` (Este documento de diseño)
  - `log_schema.json` (Esquema de validación para los registros JSON)

## 4. Ubicación de Almacenamiento
Todos los registros (logs) deberán almacenarse centralizadamente en la siguiente ruta:
`/logs/project_activity.log`

*(Nota: El sistema debe asegurar que el directorio `/logs/` exista previamente o crearlo antes de escribir el primer registro.)*

## 5. Formato de Logs
El formato obligatorio para cada línea de log o entrada en el archivo es **JSON**. Cada entrada debe contener estrictamente los siguientes campos:

1. **`timestamp`**: Fecha y hora exacta de la operación (formato recomendado ISO 8601).
2. **`project_path`**: Ruta local o absoluta del proyecto donde se efectúa el comando.
3. **`operation`**: El tipo de acción ejecutada (limitado a las operaciones arriba mencionadas).
4. **`branch`**: La rama de git donde se encuentra posicionado el repositorio al momento de la acción.
5. **`commit_message`**: El mensaje del commit asociado a la acción (generado por el sistema o ingresado).
6. **`user_prompt`**: La solicitud inicial exacta enviada por el usuario en lenguaje natural.
7. **`ai_summary`**: Un breve resumen de los cambios o de la acción llevada a cabo según la perspectiva de la IA.

## 6. Consideraciones de Implementación
- El archivo `project_activity.log` deberá operar preferentemente mediante *append* continuo (modo adjuntar). 
- Para la escritura de los logs se recomienda usar una implementación de logger que minimice bloqueos de I/O en la aplicación principal (e.g. asíncrono o thread-safe).
- Los logs permitirán el posterior análisis de eventos e identificar flujos problemáticos o realizar auditorías.
