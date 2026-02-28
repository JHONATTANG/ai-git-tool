# Gestión de Habilidades (`Skill-Manager`)

`ai-git` posee una arquitectura de Inteligencia Artificial Extensible. Eso significa que aparte de los agentes principales estáticos, el framework puede adoptar nuevas "Habilidades" (Skills) definidas por los usuarios sin tener que reescribir la lógica *core* de la herramienta.

## ¿Qué es una Habilidad?

Una habilidad es un flujo de pre-procesamiento o prompt encapsulado. Funciona como un contrato de IA.  
Si tienes necesidades muy particulares en tu empresa (ej. verificar la inclusión de *Tickets de Jira* de cierta sintaxis), el **Skill-Manager** lo manejará como un eslabón adicional inyectable.

## Creación de una Nueva Habilidad

Como base, una nueva habilidad se genera en archivos `.yaml` y se cargan vía el CLI principal:

```yaml
# Ejemplo: jira_ticket_validator.yaml
name: "Jira-Validator"
description: "Asegura que todos los flujos interactivos de commit incluyan la etiqueta del Jira."
type: "pre_commit_hook" # Indica dónde se inyecta la macro en el Orquestador
dependencies: ["Git-Detector"]
llm_instructions: |
  Eres un auditor estricto de control de calidad. 
  Debes revisar el Diffs provisto asegurando que se anexe el tag.
  Si el formato sugerido por el generador no incluye [JIRA-XXXX],
  rechaza con una excepción detallando el ticket faltante.
```

## Agregar al Sistema

Vía CLI, instalas esta instrucción al disco interno local protegido por ai-git mediante:

```bash
ai-git skill add Jira-Validator --file jira_ticket_validator.yaml
```

**Skill-Manager** se asegura de las siguientes fases:
1. **Validación Sintáctica**: Comprueba el formato de YAML y de campos obligatorios.
2. **Evaluación de Inyección**: Modifica la sub-rutina en `System-Orchestrator` de manera dinámica para incluir a `Jira-Validator` en cadena antes del `Commit-Validator`.
3. **Persistencia**: Se guarda en el directorio `./.ai-git/skills/`

## Habilidades vs Agentes Nativos

- **Agentes Nativos:** Operan a nivel código fuente (Python, TypeScript), y realizan interacciones con sistema de archivos directamente (como Project-Scanner o DB-Impact).
- **Habilidades (Skills):** Operan a nivel *Prompt Engineering* puro (Lado del texto), actúan como validadores, transpiladores lógicos o enriquecedores de contexto en la tubería y dependen enteramente del LLM provisto.
