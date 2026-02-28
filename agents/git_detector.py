import os
import json
import subprocess
from pathlib import Path

class GitDetectorAgent:
    """
    Agente: Git-Detector
    Rol: Detectar estado de Git en el proyecto.
    Objetivo: Verificar si existe repositorio Git y listar ramas si existe.
    Modo de Ejecución: Paralelo
    """
    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()
        
    def detect(self) -> dict:
        """Verifica si el directorio tiene un repositorio Git inicializado."""
        git_dir = self.project_path / ".git"
        
        # Validación de existencia de Git según las instrucciones solicitadas
        if not git_dir.exists() or not git_dir.is_dir():
            return {
                "status": "NOT_INITIALIZED",
                "branches": [],
                "current_branch": None,
                "error": None
            }
            
        # Si existe, intentar listar las ramas
        try:
            result = subprocess.run(
                ["git", "branch"],
                cwd=str(self.project_path),
                capture_output=True,
                text=True,
                check=True
            )
            
            branches = []
            current_branch = None
            
            for line in result.stdout.splitlines():
                if line.startswith("*"):
                    name = line[1:].strip()
                    current_branch = name
                    branches.append(name)
                else:
                    name = line.strip()
                    if name:
                        branches.append(name)
                        
            return {
                "status": "INITIALIZED",
                "branches": branches,
                "current_branch": current_branch,
                "error": None
            }
        except Exception as e:
            # En caso de error (ej. git no instalado pero la carpeta .git existe)
            # no generamos una excepción abrupta, devolvemos un status informativo.
            return {
                "status": "NOT_INITIALIZED",
                "branches": [],
                "current_branch": None,
                "error": f"Error running git command: {str(e)}"
            }
            
    def run(self, output_file: str = "git_status.json") -> dict:
        """Ejecuta el agente y guarda el resultado en un archivo JSON."""
        result = self.detect()
        
        output_path = self.project_path / output_file
        try:
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(result, f, indent=4)
        except Exception as e:
            result["error"] = f"Failed to write output file: {str(e)}"
            
        return result

if __name__ == "__main__":
    import sys
    
    # Permitir inyección de ruta vía CLI
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = "."
        
    agent = GitDetectorAgent(path)
    result = agent.run()
    # Output the result as JSON for the orchestrator to consume
    print(json.dumps(result, indent=4))
