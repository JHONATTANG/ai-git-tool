import json
import os
from pathlib import Path

class CLIDesignerAgent:
    """
    Agente: CLI-Designer
    Rol: Estandarizar la definición y ruteo de comandos. Proporciona la interfaz interactiva.
    Objetivo: Actuar como capa de presentación, tomando los datos crudos de otros agentes (ej. riesgo, commits)
              y formateándolos visualmente para la terminal (STDOUT/STDERR).
    Modo de Ejecución: Secuencial (Final de la cadena para renderizar)
    Inputs: output de otros agentes (diccionarios)
    Outputs: String formateado (UI text)
    """

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()

    def render_commit_suggestion(self, commit_data: dict) -> str:
        """Renderiza la salida estructurada de una sugerencia de commit validada."""
        if not commit_data or commit_data.get("status") == "ERROR":
            return "❌ No se encontraron commits válidos o hubo un error en la evaluación."

        commits = commit_data.get("valid_commits", [])
        if not commits:
            return "⚠️ No hay commits que cumplan con la especificación (Conventional Commits)."

        output = ["\n✨ Sugerencias de Commit (Validadas):\n"]
        for idx, c in enumerate(commits, 1):
            msg = c.get("message", "N/A")
            output.append(f"  {idx}. {msg}")
            
        output.append("\n💡 Selecciona uno o usa la flag --auto para aplicar el recomendado.")
        return "\n".join(output)

    def render_deploy_advice(self, advice_data: dict) -> str:
        """Renderiza en consola la recomendación del Deploy-Advisor y Risk-Analyzer."""
        if not advice_data or advice_data.get("status") == "ERROR":
            return "❌ Error al generar la recomendación de despliegue."

        context = advice_data.get("risk_context", {})
        level = context.get("level", "UNKNOWN")
        score = context.get("score", 0)
        advice_text = advice_data.get("advice", "")
        plan = advice_data.get("action_plan", [])
        is_approved = advice_data.get("approved", False)

        # Seleccionar icono y color simulado
        icon = "🟢" if is_approved else ("🟡" if level == "MEDIO" else "🔴")
        status_text = "APROBADO" if is_approved else "REVISIÓN REQUERIDA / DENEGADO"

        output = [
            f"\n{icon} Análisis de Despliegue: {status_text}",
            f"   Nivel de Riesgo: {level} (Score: {score}/5)",
            f"\n📣 Recomendación:",
            f"   {advice_text}",
            f"\n📋 Plan de Acción Recomendado:"
        ]
        
        for step in plan:
            output.append(f"   {step}")

        return "\n".join(output)

    def generate_help_spec(self) -> str:
        """Lee cli_spec.md si existe y proporciona la definición de ayuda, de lo contrario un fallback."""
        spec_path = self.project_path / "cli_spec.md"
        if spec_path.exists():
            return f"Mostrando documentación generada desde: {spec_path.name}...\n(Utiliza `ai-git <comando> --help` para más detalles)"
        return "El archivo cli_spec.md no se encontró."

    def run(self, action: str, agent_data: dict = None) -> str:
        """
        Ejecuta el renderizado correspondiente a la acción solicitada.
        """
        if action == "commit":
            return self.render_commit_suggestion(agent_data or {})
        elif action == "deploy":
            return self.render_deploy_advice(agent_data or {})
        elif action == "help":
            return self.generate_help_spec()
        else:
            return f"❌ Acción '{action}' no soportada por la CLI de presentación."

if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    
    agent = CLIDesignerAgent(path)
    # Test básico de interface
    print(agent.run("help"))
