import json
import os
import re
import subprocess
from pathlib import Path

class SecurityArchitectAgent:
    """
    Agente: Security-Architect
    Rol: Prevenir fugas de credenciales (API keys, contraseñas, tokens).
    Objetivo: Escanear el entorno (.env) y los diffs del código antes del commit para bloquear filtraciones.
    Modo de Ejecución: Paralelo (Junto con Git-Detector / Project-Scanner)
    Outputs: security_audit.json
    """

    # Expresiones regulares comunes para detectar secretos
    SECRET_PATTERNS = {
        "AWS Access Key": r"(?i)AKIA[0-9A-Z]{16}",
        "Google Cloud API Key": r"(?i)AIza[0-9A-Za-z_-]{35}",
        "Slack Token": r"(?i)xox[baprs]-[0-9a-zA-Z]{10,48}",
        "Generic Secret/Token": r"(?i)(secret|token|password|passwd|api[_-]?key)['\"]?\s*[:=]\s*['\"]?([a-zA-Z0-9\-_]{16,})['\"]?",
        "OpenAI API Key": r"(?i)sk-[a-zA-Z0-9]{48}",
        "GitHub Token": r"(?i)gh[p|u|s|r]_[a-zA-Z0-9]{36}"
    }

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()

    def check_env_files(self) -> list:
        """Verifica la existencia y formato básico de archivos .env, asegurando que no se comiteen."""
        issues = []
        env_files = list(self.project_path.glob("*.env*"))
        
        # Verificar si hay .env locales que podrían subirse si el gitignore está mal configurado
        gitignore_path = self.project_path / ".gitignore"
        gitignore_content = ""
        
        if gitignore_path.exists():
            with open(gitignore_path, "r", encoding="utf-8") as f:
                gitignore_content = f.read()

        for env_file in env_files:
            if env_file.name == ".env.example":
                continue # .env.example es seguro
            if env_file.name not in gitignore_content and "*.env" not in gitignore_content:
                issues.append(f"⚠️ El archivo '{env_file.name}' existe pero NO está en el .gitignore.")
                
        return issues

    def scan_git_diffs(self) -> list:
        """Escanea los cambios no comiteados (staged y unstaged) por posibles secretos."""
        issues = []
        try:
            # Obtener diff de cambios y staged
            result = subprocess.run(
                ["git", "diff", "HEAD"], 
                cwd=str(self.project_path), 
                capture_output=True, 
                text=True
            )
            
            diff_text = result.stdout
            
            # Si no es un repo git válido o no hay HEAD, atrapamos el error u omitimos silenciosamente
            if result.returncode != 0:
                result = subprocess.run(
                    ["git", "diff"], 
                    cwd=str(self.project_path), 
                    capture_output=True, 
                    text=True
                )
                diff_text = result.stdout
                
            if not diff_text:
                return issues

            # Analizar el diff buscando secretos solo en lineas añadidas (+)
            for line in diff_text.splitlines():
                if line.startswith("+") and not line.startswith("+++"):
                    for secret_name, pattern in self.SECRET_PATTERNS.items():
                        if re.search(pattern, line):
                            # NO exponemos el secreto real en el log
                            issues.append(f"🔴 ¡Fuga detectada! Posible '{secret_name}' encontrado en las modificaciones locales.")
                            
        except Exception as e:
            issues.append(f"Error escaneando diffs: {str(e)}")
            
        return issues

    def run(self, output_file: str = "security_audit.json") -> dict:
        """Ejecuta el escaneo completo y determina si el commit debe ser bloqueado."""
        env_issues = self.check_env_files()
        diff_issues = self.scan_git_diffs()
        
        total_issues = env_issues + diff_issues
        
        status = "PASSED" if not total_issues else "FAILED"
        
        result = {
            "status": status,
            "blocked": len(diff_issues) > 0, # Solo bloqueamos si hay difs con secretos reales, los warn en env no bloquean forzosamente
            "issues_found": len(total_issues),
            "details": {
                "environment_warnings": env_issues,
                "diff_violations": diff_issues
            }
        }
        
        output_path = self.project_path / output_file
        try:
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(result, f, indent=4)
        except Exception as e:
            result["error"] = f"Failed to save security report: {str(e)}"
            
        return result

if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    
    agent = SecurityArchitectAgent(path)
    print(json.dumps(agent.run(), indent=4))
