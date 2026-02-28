# Arquitectura del Agente Skill-Manager

## Roles y Responsabilidades
El **Skill-Manager** es el responsable de gestionar las habilidades extendidas del asistente `ai-git`. Permite a los usuarios ampliar las capacidades de la IA agregando nuevos prompts, flujos de trabajo o directrices en lenguaje natural.

### Objetivo Principal
Permitir la configuración dinámica del sistema mediante comandos como:
`ai-git skill add "Advanced Git Experience"`

## Especificaciones del Agente

- **Nombre del Agente**: `Skill-Manager`
- **Rol**: Sistema de habilidades IA / Gestión de conocimiento dinámico.
- **Modo de Ejecución**: `Parallel` (Se ejecuta en paralelo junto con otras operaciones del CLI).
- **Dependencias**:
  - Requiere de **CLI-Designer** para registrar y exponer los comandos relacionados con la gestión de skills (ej. `skill add`, `skill remove`, `skill list`).

## Entradas (Inputs)
- Argumentos del CLI capturados a través del **System-Orchestrator** y configurados por el **CLI-Designer**.
- Archivos locales que contengan definiciones de skills (ej. `.md`, `.json`, `.yaml`).

## Salidas (Outputs)
- `skills_architecture.md` (Este documento).
- Actualización del almacenamiento interno de skills (ej. archivos de configuración en el directorio del proyecto o a nivel global del usuario).

## Flujo de Trabajo
1. El usuario ejecuta el comando para añadir una nueva habilidad: `ai-git skill add "Descripción de la habilidad"`.
2. El comando es parseado por el CLI y derivado al **Skill-Manager**.
3. El **Skill-Manager** toma la descripción o el archivo de origen y lo formatea a un formato estandarizado que el resto de los agentes (como el **Commit-Generator** o el **Git-Init-Advisor**) pueden entender y acatar.
4. La nueva habilidad se guarda en el repositorio local de configuraciones del proyecto o global del entorno.
5. Se provee retroalimentación al usuario sobre el éxito de la operación.
