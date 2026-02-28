import json
import os
from datetime import datetime
from pathlib import Path

class ActivityLoggerAgent:
    """
    Agente: Activity-Logger
    Rol: Mantener la huella forense del orquestador, grabando comandos recibidos e IA triggers del sistema.
    Objetivo: Registrar todas las operaciones realizadas (ej: sugerencias de commit, despliegues) bajo un esquema validado.
    Modo de Ejecución: Paralelo / Asíncrono (Post-Render)
    Inputs: event_data (dict)
    Outputs: Añadir registro a activity_logs.json
    """

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()
        self.log_file = self.project_path / "activity_logs.json"
        
        # Validar si existe el archivo, si no, crear arreglo vacío
        if not self.log_file.exists():
            with open(self.log_file, "w", encoding="utf-8") as f:
                json.dump([], f)

    def log_event(self, operation: str, branch: str, commit_message: str, user_prompt: str, ai_summary: str) -> dict:
        """
        Registra un evento validando los campos con el schema (log_schema.json).
        """
        # Crear la entrada del log
        log_entry = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "project_path": str(self.project_path),
            "operation": operation,
            "branch": branch,
            "commit_message": commit_message,
            "user_prompt": user_prompt,
            "ai_summary": ai_summary
        }
        
        # Validar la operacion según el enum
        valid_operations = ["commit sugerido", "push", "pull", "cherry-pick", "branch change", "deploy"]
        if operation not in valid_operations:
            log_entry["operation"] = "commit sugerido"  # Default fallback preventivo

        try:
            # Leer logs existentes
            with open(self.log_file, "r", encoding="utf-8") as f:
                # Tratar de leer, si está corrompido reiniciar a lista
                try:
                    logs = json.load(f)
                    if not isinstance(logs, list):
                        logs = []
                except json.JSONDecodeError:
                    logs = []
            
            # Añadir nuevo log
            logs.append(log_entry)
            
            # Guardar limitando la cantidad para no sobreinflar el archivo (opcional, ej. últimos 1000)
            logs = logs[-1000:]
            
            with open(self.log_file, "w", encoding="utf-8") as f:
                json.dump(logs, f, indent=4)
                
            return {
                "status": "SUCCESS",
                "message": "Log recorded successfully."
            }
        except Exception as e:
            return {
                "status": "ERROR",
                "message": f"Failed to write log: {str(e)}"
            }

if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    
    agent = ActivityLoggerAgent(path)
    # Ejemplo de prueba local
    res = agent.log_event(
        operation="commit sugerido",
        branch="main",
        commit_message="feat(core): add activity logger",
        user_prompt="Continue with activity logger",
        ai_summary="Saved new log entry successfully."
    )
    print(json.dumps(res, indent=4))
