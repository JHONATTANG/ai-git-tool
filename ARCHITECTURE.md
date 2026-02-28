# Arquitectura del Sistema: AI Git Deployment Tool

La arquitectura de `ai-git` está fundamentada en un **Sistema Multi-Agente (MAS)** liderado por un orquestador. El sistema distribuye tareas específicas de análisis y codificación a agentes autónomos, lo que permite un procesamiento condicional, paralelo y secuencial altamente escalable.

## Diseño de Alto Nivel

```mermaid
graph TD
    User([Usuario / CLI]) --> Router[CLI-Designer (Routing)]
    Router --> Orchestrator[System-Orchestrator]
    
    Orchestrator --> |Parallel| Scanner[Project-Scanner]
    Orchestrator --> |Parallel| GitDet[Git-Detector]
    
    Scanner --> |Dependencies| DB[DB-Impact-Analyzer]
    GitDet --> |Dependencies| Branch[Branch-Analyzer]
    GitDet --> |Dependencies| CommitGen[Commit-Generator]
    
    CommitGen --> |Sequential| Validator[Commit Validator]
    Validator --> |Sequential| Risk[Risk-Analyzer]
    Risk --> |Sequential| Deploy[Deploy-Advisor]
    
    Orchestrator -.-> Logger[Activity-Logger (Telemetry)]
    Orchestrator -.- Security[Security-Architect]
    Orchestrator --> SkillMgr[Skill-Manager (Extensibility)]
```

## Patrones de Ejecución

1. **Flujos Paralelos (Parallel):**
   Los agentes como `Project-Scanner` y `Git-Detector` operan de forma independiente para acelerar el análisis pasivo (ej. leer la estructura o `.git`).
2. **Flujos Secuenciales (Sequential):**
   Agentes de toma de decisión o validación que dependen inherentemente de un output previo, por ejemplo, el `Conventional Commit Validator` debe esperar el JSON sugerido por el `Commit-Generator`.
3. **Flujos Condicionales:**
   En casos donde, por ejemplo, `Git-Detector` devuelve un estado inactivo (sin repositorio inicializado), el orquestador activará de forma condicional al `Git-Init-Advisor` para proceder a proponer un archivo de inicio `.gitignore` e instalación de git.

## Capas Lógicas

1. **Capa de Interfaces de Entrada:** Controlada por `CLI-Designer`, maneja el paso de argumentos, *flags* y renderizado al usuario en la terminal.
2. **Capa del Contexto y Orquestación:** `System-Orchestrator` consolida el árbol lógico, validando que componentes como `git_status.json` y `project_structure.json` se pasen a los siguientes módulos de toma de decisiones.
3. **Capa de Seguridad y Auditoría:** `Security-Architect` cruza verificaciones contra exposiciones y dependencias; `Activity-Logger` traza el recorrido en todo momento para generar los `activity_logs.json`.
4. **Capa de Extensibilidad:** A través de un `Skill-Manager` se manejan plantillas de sistema (skills) dinámicos que no modifican el core de código de la app general.
