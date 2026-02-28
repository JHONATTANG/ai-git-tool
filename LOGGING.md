# Sistema de Auditoría y Logging (`Activity-Logger`)

Para mantener entornos predecibles e impedir la "caja negra" que usualmente suponen las herramientas de IA, `ai-git` cuenta con el agente **Activity-Logger** para un rastreo exhaustivo.

## Objetivos del Registro

1. **Rastrear las decisiones:** Por qué un modelo recomendó "rechazar un despliegue".
2. **Telemetría:** Saber qué comandos son los más utilizados y su tiempo de procesamiento en los agentes.
3. **Auditoría Forense:** Útil si un despliegue fue forzado cruzando una bandera roja.

## Estructura de `activity_logs.json`

El agente mantendrá un archivo en tiempo real de estilo JSON-Lines o un arreglo estricto anexado por cada comando ejecutado.

### Ejemplo de Bloque de Registro

```json
{
  "execution_id": "req-98fbc1b0-7a0e",
  "timestamp": "2026-03-01T14:30:00Z",
  "command_executed": "ai-git commit --auto",
  "user_context": "",
  "agents_involved": ["System-Orchestrator", "Project-Scanner", "Git-Detector", "Commit-Generator", "Commit-Validator", "Activity-Logger"],
  "llm_interactions": [
    {
      "agent": "Commit-Generator",
      "model": "gpt-4-turbo",
      "prompt_tokens_used": 450,
      "completion_tokens_used": 35,
      "cost_estimation": 0.005
    }
  ],
  "outcome": {
    "status": "success",
    "commit_hash": "a1b2c3d4",
    "warnings": []
  }
}
```

## Niveles de Registro

Aunque la salida del CLI es amigable e iconográfica, el `Activity-Logger` almacena logs en diferentes niveles para depuración interna (DEBUG) que pueden listarse si el usuario emite `--verbose` en la línea de comando.

- `INFO`: Operaciones estándar exitosas, como "Análisis detectado como Python".
- `WARN`: Archivos sensibles detectados, alertas del Risk-Analyzer o advertencias del Linting/Validación.
- `ERROR`: Fallos críticos del sistema, desconexión de API (OpenAI/Gemini down), o falta de permisos en el FS.
- `DEBUG`: Respuestas crudas del modelo de Lenguaje y tiempos internos de procesamiento del Dispatcher.

## Retención y Privacidad

- **Rotación**: Los logs en `./.ai-git/logs/` se rotan cada que sobrepasan 5 MB para no llenar el espacio de trabajo local del usuario.
- **Privacidad Local**: **Ningún código fuente es enviado a servidores terceros aparte de los endpoints explícitos del LLM aprobado en las variables del entorno del usuario.** Los logs forenses existen de forma 100% aislada en la máquina cliente.
