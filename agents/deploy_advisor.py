import json
import os
from typing import Dict, Any

class DeployAdvisor:
    """
    Agente 10: Deploy-Advisor
    Rol: Recomendar despliegue
    Objetivo: Indicar staging/production, si requiere aprobación, estrategia de deploy
    Inputs: risk_level.json, branch_strategy.md
    Outputs: deploy_recommendation.md
    Dependencias: Risk-Analyzer, Branch-Analyzer
    Modo de Ejecución: Secuencial
    """

    def __init__(self, project_path: str):
        self.project_path = project_path
        self.system_prompt = self._load_system_prompt()

    def _load_system_prompt(self) -> str:
        return """
        Eres el agente Deploy-Advisor.
        Tu rol es emitir recomendaciones ejecutables de cómo lanzar la rama
        basadas en el nivel de riesgo (risk_level.json) y la estrategia de ramas (branch_strategy.md).
        Debes indicar si va a staging o production, si requiere aprobación manual y la estrategia de deploy.
        
        Debes generar un reporte final en formato Markdown.
        """

    def run(self, risk_level_path: str, branch_strategy_path: str) -> str:
        """
        Ejecuta el análisis leyendo el riesgo y la estrategia de ramas para
        generar el deploy_recommendation.md.
        """
        print("[Deploy-Advisor] Evaluando recomendaciones de despliegue...")
        
        # 1. Leer nivel de riesgo (simulado)
        risk_level_data = {"risk": "Medium"}
        if risk_level_path and os.path.exists(risk_level_path):
            try:
                with open(risk_level_path, 'r', encoding='utf-8') as f:
                    risk_level_data = json.load(f)
            except Exception as e:
                print(f"[Deploy-Advisor] Advertencia: No se pudo leer {risk_level_path}: {e}")

        # 2. Leer estrategia de ramas (simulado)
        branch_strategy = "Flujo de trabajo de ramificación estándar."
        if branch_strategy_path and os.path.exists(branch_strategy_path):
            try:
                with open(branch_strategy_path, 'r', encoding='utf-8') as f:
                    branch_strategy = f.read()
            except Exception as e:
                print(f"[Deploy-Advisor] Advertencia: No se pudo leer {branch_strategy_path}: {e}")

        # 3. Lógica de recomendación (Simulación o llamada a LLM)
        report = self._generate_report(risk_level_data, branch_strategy)

        # 4. Guardar salida
        output_path = os.path.join(self.project_path, "deploy_recommendation.md")
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(report)
            print(f"[Deploy-Advisor] Recomendación generada exitosamente en: {output_path}")
        except Exception as e:
            print(f"[Deploy-Advisor] Error al guardar reporte: {e}")
            return None
            
        return output_path

    def _generate_report(self, risk_data: Dict[str, Any], branch_strategy: str) -> str:
        """
        Genera el contenido del deploy_recommendation.md.
        """
        # Extraer nivel de riesgo
        risk = str(risk_data.get("risk", "Medium")).lower()
        
        # Definir recomendaciones base
        environment = "Staging -> Production"
        requires_approval = "Sí"
        strategy = "Blue/Green Deployment"
        
        if risk == "low":
            environment = "Production (Directo)"
            requires_approval = "No (Auto-Deploy)"
            strategy = "Rolling Update"
        elif risk == "high":
            environment = "Staging Múltiple -> QA -> Production"
            requires_approval = "Sí (Múltiples aprobadores: QA, Sec)"
            strategy = "Canary Release"
            
        # Extraer un pequeño resumen de branch_strategy (solo primera linea)
        branch_summary = branch_strategy.split('\n')[0] if branch_strategy else "Indefinida"
        if len(branch_summary) > 60:
            branch_summary = branch_summary[:57] + "..."
            
        return f"""# 🚀 Recomendación de Despliegue (Deploy Recommendation)

## 📋 Resumen de la Evaluación
- **Nivel de Riesgo Analizado:** {risk.capitalize()}
- **Contexto de Ramas:** {branch_summary}

## 🎯 Plan de Acción Recomendado

### Entorno Destino
- **Ruta de Despliegue:** `{environment}`

### Requisitos de Aprobación
- **¿Requiere Aprobación Manual?:** **{requires_approval}**

### Estrategia de Despliegue (Deploy Strategy)
- **Estrategia Sugerida:** `{strategy}`

## 💡 Criterio del Deploy-Advisor
Esta recomendación se basa en la evaluación cruzada entre la vulnerabilidad o la criticidad del código modificado (determinado por el Risk-Analyzer) y el flujo de trabajo actual del equipo (establecido en Branch-Analyzer). 

---
*Generado automáticamente por Deploy-Advisor*
"""

if __name__ == "__main__":
    # Prueba del agente
    advisor = DeployAdvisor(project_path=".")
    # advisor.run("risk_level.json", "branch_strategy.md")
