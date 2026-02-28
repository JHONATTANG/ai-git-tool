import json
import os
import re
from pathlib import Path

class CommitValidatorAgent:
    """
    Agente: Commit-Validator
    Rol: Validar calidad del commit
    Objetivo: Asegurar que los mensajes de commit generados cumplan con la especificación de Conventional Commits.
    Modo de Ejecución: Secuencial
    Dependencias: Commit-Generator
    Inputs: commit_suggestions.json
    Outputs: validated_commit.json
    """
    
    # Expresión regular para validar Conventional Commits
    # Formato: <tipo>[ámbito opcional]: <descripción>
    CONVENTIONAL_COMMIT_REGEX = re.compile(
        r"^(build|chore|ci|docs|feat|fix|perf|refactor|revert|style|test)(\([a-zA-Z0-9_\-\.]+\))?!?: .+$"
    )

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()

    def validate_message(self, message: str) -> dict:
        """
        Valida un único mensaje de commit.
        Retorna un diccionario indicando si es válido y la razón si no lo es.
        """
        if not message:
            return {"valid": False, "reason": "Empty message"}

        lines = message.strip().splitlines()
        if not lines:
            return {"valid": False, "reason": "Empty message"}

        header = lines[0]
        
        is_valid = bool(self.CONVENTIONAL_COMMIT_REGEX.match(header))
        
        if not is_valid:
            return {
                "valid": False, 
                "reason": "Header does not match Conventional Commits format (e.g. 'feat(auth): add login')"
            }
            
        # Validar longitud recomendada del header (50 caracteres ideal, máximo 72)
        if len(header) > 72:
            return {
                "valid": False,
                "reason": "Header is longer than 72 characters"
            }

        return {"valid": True, "reason": "Valid"}

    def validate(self) -> dict:
        """
        Lee los commits sugeridos, los valida y determina su calidad.
        """
        input_path = self.project_path / "commit_suggestions.json"
        
        if not input_path.exists():
            return {
                "status": "ERROR",
                "message": "Input file commit_suggestions.json not found.",
                "valid_commits": []
            }

        try:
            with open(input_path, "r", encoding="utf-8") as f:
                suggestions_data = json.load(f)
        except Exception as e:
            return {
                "status": "ERROR",
                "message": f"Failed to read commit_suggestions.json: {str(e)}",
                "valid_commits": []
            }

        suggestions = []
        
        # Soportar diferentes formatos de respuesta del generador de commits
        if isinstance(suggestions_data, dict):
            if "suggestions" in suggestions_data:
                suggestions = suggestions_data["suggestions"]
            elif "commits" in suggestions_data:
                suggestions = suggestions_data["commits"]
            else:
                suggestions = [suggestions_data]
        elif isinstance(suggestions_data, list):
            suggestions = suggestions_data

        valid_commits = []
        invalid_commits = []

        for item in suggestions:
            # Extraer el mensaje, soportando posibles llaves distintas
            if isinstance(item, str):
                message = item
                item_data = {"message": item}
            else:
                message = item.get("message", item.get("commit_message", ""))
                item_data = item
                
            validation_result = self.validate_message(message)
            
            commit_info = {
                "message": message,
                "validation": validation_result,
                "original_data": item_data
            }
            
            if validation_result["valid"]:
                valid_commits.append(commit_info)
            else:
                invalid_commits.append(commit_info)

        # Seleccionamos el "mejor" commit validado (el primero que sea válido)
        recommended_commit = valid_commits[0] if valid_commits else None
        
        status = "SUCCESS" if valid_commits else ("ERROR" if not invalid_commits else "WARNING")
        
        return {
            "status": status,
            "message": "Validación completada." if valid_commits else "Ningún commit sugerido es válido.",
            "total_evaluated": len(suggestions),
            "valid_count": len(valid_commits),
            "invalid_count": len(invalid_commits),
            "recommended_commit": recommended_commit,
            "valid_commits": valid_commits,
            "invalid_commits": invalid_commits
        }

    def run(self, output_file: str = "validated_commit.json") -> dict:
        """Ejecuta el agente y guarda el resultado en un archivo JSON."""
        result = self.validate()
        output_path = self.project_path / output_file
        
        try:
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(result, f, indent=4)
        except Exception as e:
            result["status"] = "ERROR"
            result["message"] = f"Failed to write output file: {str(e)}"
            
        return result

if __name__ == "__main__":
    import sys
    
    # Permitir inyección de ruta vía CLI
    path = sys.argv[1] if len(sys.argv) > 1 else "."
        
    agent = CommitValidatorAgent(path)
    result = agent.run()
    
    print(json.dumps(result, indent=4))
