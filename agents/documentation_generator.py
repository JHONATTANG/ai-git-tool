import json
import os
from datetime import datetime
from pathlib import Path

class DocumentationGeneratorAgent:
    """
    Agente: Documentation-Generator
    Rol: Centralizar outputs y reportes en Markdown.
    Objetivo: Consolidar los resultados de todos los agentes analíticos (Git, Security, Risk, DB) 
              en un reporte unificado `summary.md` u otros documentos clave.
    Modo de Ejecución: Asíncrono / Final
    Inputs: Archivos .json generados por otros agentes
    Outputs: summary.md actualizado
    """

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()
        
    def _safe_load_json(self, filename: str) -> dict:
        """Carga un JSON de forma segura, retornando un dict vacío si falla o no existe."""
        filepath = self.project_path / filename
        if filepath.exists():
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        return {}

    def generate_summary(self) -> dict:
        """Recolecta la telemetría actual y escribe un reporte unificado en MD."""
        # 1. Recolectar datos
        project_data = self._safe_load_json("project_structure.json")
        git_data = self._safe_load_json("git_status.json")
        commit_data = self._safe_load_json("validated_commit.json")
        risk_data = self._safe_load_json("risk_report.json")
        security_data = self._safe_load_json("security_audit.json")
        
        # 2. Iniciar el documento Markdown
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        lines = [
            "# 📊 Reporte Consolidado de Despliegue (ai-git)",
            f"> **Generado el:** {now_str}",
            f"> **Proyecto:** `{self.project_path.name}`",
            "",
            "---",
            ""
        ]
        
        # 3. Sección de Entorno y Git
        lines.append("## 📦 Estado del Repositorio y Entorno")
        status_git = git_data.get("status", "Desconocido")
        branch = git_data.get("current_branch", "N/A")
        lines.append(f"- **Git Status:** {status_git}")
        if status_git == "INITIALIZED":
            lines.append(f"- **Rama Actual:** `{branch}`")
            
        langs = project_data.get("metadata", {}).get("languages", [])
        if langs:
            lines.append(f"- **Lenguajes Principales:** {', '.join(langs)}")
            
        lines.append("")
            
        # 4. Sección de Auditoría de Seguridad
        lines.append("## 🛡️ Auditoría de Seguridad")
        sec_status = security_data.get("status", "NO EJECUTADA")
        issues = security_data.get("issues_found", 0)
        
        if sec_status == "PASSED":
            lines.append("✅ **Aprobado:** No se detectaron fugas evidentes de credenciales en el entorno ni en los diffs.")
        elif sec_status == "FAILED":
            lines.append(f"❌ **Fallido:** Se encontraron {issues} problemas de seguridad.")
            det_diffs = security_data.get("details", {}).get("diff_violations", [])
            for d in det_diffs:
                lines.append(f"  - {d}")
        else:
            lines.append("⚠️ *La auditoría de seguridad no fue ejecutada o sus resultados no están disponibles.*")
            
        lines.append("")
        
        # 5. Sección de Commits y Riesgo
        lines.append("## 📈 Evaluación de Riesgo y Commits")
        risk_level = risk_data.get("risk_level", "UNKNOWN")
        advice = risk_data.get("deployment_advice", "No hay consejo disponible.")
        
        lines.append(f"- **Nivel de Riesgo Global:** `{risk_level}`")
        lines.append(f"- **Consejo de Despliegue:** {advice}")
        
        valid_commits = commit_data.get("valid_commits", [])
        if valid_commits:
            rec = commit_data.get("recommended_commit", valid_commits[0])
            msg = rec.get("message", "N/A")
            lines.append("\n**Commit Sugerido (Validado):**")
            lines.append(f"> `{msg}`")
        
        lines.append("")
        
        # 6. Guardar en disco
        summary_path = self.project_path / "summary.md"
        
        try:
            with open(summary_path, "w", encoding="utf-8") as f:
                f.write("\n".join(lines))
                
            return {
                "status": "SUCCESS",
                "message": "Reporte resumen generado exitosamente.",
                "file": "summary.md"
            }
        except Exception as e:
            return {
                "status": "ERROR",
                "message": f"Error escribiendo summary.md: {str(e)}"
            }

    def run(self) -> dict:
        """Ejecuta todos los generadores de documentación disponibles."""
        return self.generate_summary()

if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    
    agent = DocumentationGeneratorAgent(path)
    result = agent.run()
    print(json.dumps(result, indent=4))
