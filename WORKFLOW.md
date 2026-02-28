# Flujo de Trabajo (Workflow) del Sistema

El sistema `ai-git` sigue un ciclo de vida bien definido desde la invocación del comando en la CLI hasta la resolución final o recomendación de despliegue. Dependiendo del comando ejecutado (ver `CLI_USAGE.md`), algunas fases pueden omitirse. El ciclo general para un despliegue y análisis completo de commit es el siguiente.

## Diagrama de Secuencia de un Commit Inteligente

```mermaid
sequenceDiagram
    participant User as Usuario CLI
    participant Router as CLI-Designer
    participant Orch as System-Orchestrator
    participant Scan as (Project-Scanner & Git-Detector)
    participant CGen as Commit-Generator
    participant CVal as Commit-Validator
    participant Sec as Security-Architect

    User->>Router: `ai-git commit --auto`
    Router->>Orch: Dispatch Task(CommitGen)
    
    par Análisis de Contexto
        Orch->>Scan: Detectar Estado (.git, archivos tocados)
        Scan-->>Orch: `git_status.json` & `project_structure.json`
    end
    
    Orch->>Sec: Scanning Pre-flight
    Sec-->>Orch: Security PASS (No leaks)
    
    Orch->>CGen: Enviar "diffs" al LLM
    CGen-->>Orch: Devuelve candidato (`commit_suggestions.json`)
    
    Orch->>CVal: Auditar estructura del commit
    alt Inválido (Ej: "hice un cambio: x")
        CVal-->>Orch: FAIL Format
        Orch->>CGen: Retry Prompt (Strict Mode)
        CGen-->>CVal: Candidate v2 (Ej: "feat(auth): login forms")
    else Válido ("feat(core): ...")
        CVal-->>Orch: PASS (`validated_commit.json`)
    end
    
    Orch->>Router: Commit OK. Aplicar.
    Router->>User: ✅ Commit "[feat]: ..." realizado
```

## Fases de Ejecución

### Fase 1: Recolección y Entendimiento Pasivo
Todo proceso de la herramienta comienza con ignorar el problema activo y enfocarse en *entender* el entorno actual donde corre la terminal.
- El **Project-Scanner** construye un mapa rápido (`summary.md`) viendo package.json, requirements.txt, o Dockerfiles.
- El **Git-Detector** proporciona una instantánea real del árbol de trabajo actual, detectando si algo no ha sido agregado (*staged*) o modificado.

### Fase 2: Acción Principal
Un comando puntual (ej. evaluar un despliegue) utilizará los datos descubiertos. Para un *Deploy Check*:
- El **DB-Impact-Analyzer** revisa si hay carpetas de migraciones sucias. Si existen, le avisa al riesgo.
- El **Risk-Analyzer** evalúa la suma de cambios y determina la gravedad.
- El **Deploy-Advisor** formula la recomendación humana final que se le pasará al router.

### Fase 3: Telemetría y Cierre
Sin importar el éxito o fracaso:
- El **System-Orchestrator** finaliza el ciclo notificando al **Activity-Logger**.
- Se escriben las huellas del comando y los tokens consumidos de la API hacia `activity_logs.json`.
- El **CLI-Designer** pinta en terminal la salida final cerrando el programa con *exit code* 0 o 1.
