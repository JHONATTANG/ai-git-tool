import json
import os
import shutil
from pathlib import Path

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False

class SkillManagerAgent:
    """
    Agente: Skill-Manager
    Rol: Manejar extensiones personalizadas (Habilidades/Skills) en lenguaje natural.
    Objetivo: Agregar y validar configuraciones en .ai-git/skills/ que extenderán el contexto del Orquestador.
    Modo de Ejecución: Asíncrono / Condicional (Comando CLI específico)
    Inputs: Ruta a un archivo YAML o JSON.
    Outputs: Almacenamiento validado del Skill en el directorio interno del proyecto.
    """

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()
        self.skills_dir = self.project_path / ".ai-git" / "skills"
        
        # Crear directorio oculto si no existe
        if not self.skills_dir.exists():
            self.skills_dir.mkdir(parents=True, exist_ok=True)
            
    def _parse_file(self, file_path: Path) -> dict:
        """Parsea el archivo asumiendo JSON o YAML."""
        ext = file_path.suffix.lower()
        with open(file_path, "r", encoding="utf-8") as f:
            if ext == ".json":
                return json.load(f)
            elif ext in [".yaml", ".yml"]:
                if HAS_YAML:
                    return yaml.safe_load(f)
                else:
                    # Fallback muy rudimentario si no existe el módulo yaml
                    content = {}
                    for line in f.readlines():
                        line = line.strip()
                        if line and not line.startswith("#") and ":" in line:
                            parts = line.split(":", 1)
                            key = parts[0].strip()
                            val = parts[1].strip().strip("\"'")
                            content[key] = val
                    return content
            else:
                raise ValueError(f"Formato no soportado: {ext}")

    def add_skill(self, skill_name: str, file_path: str) -> dict:
        """
        Valida e instala un nuevo skill en el repositorio analizado.
        """
        source_path = Path(file_path).resolve()
        
        if not source_path.exists():
            return {
                "status": "ERROR",
                "message": f"Archivo de habilidad no encontrado: {source_path}"
            }

        try:
            # Validar formato
            parsed_skill = self._parse_file(source_path)
            
            # Chequear campos obligatorios
            required_keys = ["name", "description", "type", "llm_instructions"]
            missing_keys = [k for k in required_keys if k not in parsed_skill]
            
            if missing_keys:
                return {
                    "status": "ERROR",
                    "message": f"Skill inválido. Faltan las llaves: {', '.join(missing_keys)}"
                }
                
            # Sobrescribir el nombre por seguridad basado en el comando CLI
            parsed_skill["name"] = skill_name
            
            # Guardar en el directorio interno como JSON normalizado
            dest_file = self.skills_dir / f"{skill_name.replace(' ', '_').lower()}.json"
            
            with open(dest_file, "w", encoding="utf-8") as f:
                json.dump(parsed_skill, f, indent=4)
                
            return {
                "status": "SUCCESS",
                "message": f"Skill '{skill_name}' instalado correctamente en '.ai-git/skills/'.",
                "skill": parsed_skill
            }
            
        except Exception as e:
            return {
                "status": "ERROR",
                "message": f"Fallo al agregar el skill: {str(e)}"
            }

    def list_skills(self) -> dict:
        """Devuelve una lista de los skills instalados."""
        skills = []
        for file in self.skills_dir.glob("*.json"):
            try:
                with open(file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    skills.append(data)
            except:
                pass
                
        return {
            "status": "SUCCESS",
            "total": len(skills),
            "skills": skills
        }

if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    
    agent = SkillManagerAgent(path)
    # Ejemplo: listar los instalados
    print(json.dumps(agent.list_skills(), indent=4))
