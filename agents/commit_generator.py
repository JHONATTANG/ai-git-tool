import json
import os
from typing import Dict, Any, List

class CommitGeneratorAgent:
    """
    Agente: Commit-Generator
    Rol: Generar mensajes de commit
    Objetivo: Crear mensajes siguiendo Conventional Commits.
    Inputs: Prompt del usuario, project_structure.json
    Outputs: commit_suggestions.json
    Dependencias: Project-Scanner
    Modo de Ejecución: Paralelo
    """

    def __init__(self, project_path: str):
        self.project_path = project_path
        self.system_prompt = self._load_system_prompt()

    def _load_system_prompt(self) -> str:
        return """
        Eres el agente Commit-Generator.
        Tu rol es generar sugerencias de mensajes de commit basados en el prompt del usuario 
        y la estructura del proyecto afectada.
        
        Debes seguir estrictamente el formato Conventional Commits:
        type(scope): message
        
        Tipos obligatorios permitidos:
        feat, fix, docs, refactor, test, chore, perf, ci, build
        """

    def run(self, user_prompt: str, project_structure_path: str) -> str:
        """
        Genera sugerencias de commit y las guarda en commit_suggestions.json
        """
        print("[Commit-Generator] Evaluando prompt y estructura para sugerir commits...")
        
        # 1. Leer project_structure.json (simulado/real)
        project_data = {}
        if project_structure_path and os.path.exists(project_structure_path):
            try:
                with open(project_structure_path, 'r', encoding='utf-8') as f:
                    project_data = json.load(f)
            except Exception as e:
                print(f"[Commit-Generator] Advertencia: No se pudo leer {project_structure_path}: {e}")

        # 2. Lógica de generación (Simulación o llamada a LLM)
        suggestions = self._generate_commit_suggestions(user_prompt, project_data)

        # 3. Guardar salida
        output_path = os.path.join(self.project_path, "commit_suggestions.json")
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(suggestions, f, indent=4, ensure_ascii=False)
            print(f"[Commit-Generator] Sugerencias generadas exitosamente en: {output_path}")
        except Exception as e:
            print(f"[Commit-Generator] Error al guardar sugerencias: {e}")
            return None
            
        return output_path

    def _generate_commit_suggestions(self, user_prompt: str, project_data: Dict[str, Any]) -> Dict[str, List[str]]:
        """
        Genera una lista de sugerencias de commits basadas en el prompt.
        Esta es una simulación de lo que haría un LLM considerando la convención.
        """
        prompt_lower = user_prompt.lower()
        
        # Lógica heurística básica para simular la detección del tipo
        commit_type = "chore"
        if "arregla" in prompt_lower or "fix" in prompt_lower or "error" in prompt_lower:
            commit_type = "fix"
        elif "agrega" in prompt_lower or "nueva" in prompt_lower or "feat" in prompt_lower:
            commit_type = "feat"
        elif "doc" in prompt_lower or "readme" in prompt_lower:
            commit_type = "docs"
        elif "refactor" in prompt_lower:
            commit_type = "refactor"
        elif "test" in prompt_lower or "prueba" in prompt_lower:
            commit_type = "test"
        elif "perf" in prompt_lower or "optimiza" in prompt_lower:
            commit_type = "perf"
            
        scope = "core"
        if "ui" in prompt_lower or "frontend" in prompt_lower:
            scope = "ui"
        elif "api" in prompt_lower or "backend" in prompt_lower:
            scope = "api"
        elif "db" in prompt_lower or "base de datos" in prompt_lower:
            scope = "db"
            
        # Generar algunas sugerencias variables
        suggestions = {
            "sugerencias": [
                f"{commit_type}({scope}): {user_prompt}",
                f"{commit_type}({scope}): actualiza componentes y {user_prompt}",
                f"{commit_type}(global): implementa {user_prompt}"
            ]
        }
        
        return suggestions

if __name__ == "__main__":
    # Prueba del agente
    generator = CommitGeneratorAgent(project_path=".")
    # generator.run("arregla el error de login", "project_structure.json")
