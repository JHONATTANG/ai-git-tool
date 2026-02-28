import json
import os
import re
from pathlib import Path

class RiskAnalyzerAgent:
    """
    Agente: Risk-Analyzer
    Rol: Ponderar el impacto de un commit sobre 'deploy-prod' determinando el riesgo de regresiones.
    Objetivo: Asignar un nivel de severidad (BAJO, MEDIO, ALTO) basado en el tipo de cambio y los archivos afectados.
    Modo de Ejecución: Secuencial
    Dependencias: Commit-Validator, DB-Impact-Analyzer
    Inputs: validated_commit.json, db_impact_report.md
    Outputs: risk_level.json
    """

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()
        
        # Ponderaciones base por tipo de commit
        self.TYPE_RISK_MAP = {
            "feat": 2,      # Medio
            "fix": 2,       # Medio
            "refactor": 3,  # Alto (posibles regresiones ocultas)
            "perf": 2,      # Medio
            "build": 1,     # Bajo-Medio
            "ci": 1,        # Bajo-Medio
            "chore": 0,     # Muy Bajo
            "docs": 0,      # Muy Bajo
            "style": 0,     # Muy Bajo
            "test": 0,      # Muy Bajo
            "revert": 3     # Alto (revierte código)
        }
        
        # Ámbitos (scopes) críticos que aumentan el riesgo
        self.CRITICAL_SCOPES = ["auth", "security", "db", "core", "config", "payment", "database"]

    def _extract_type_and_scope(self, message: str):
        """Extrae el tipo y ámbito del mensaje de commit (asumiendo formato validado)."""
        match = re.match(r"^([a-z]+)(?:\(([^)]+)\))?:", message)
        if match:
            return match.group(1), match.group(2)
        return "unknown", None

    def analyze(self) -> dict:
        """
        Lee los commits validados y determina el nivel de riesgo global para el despliegue.
        """
        input_path = self.project_path / "validated_commit.json"
        
        if not input_path.exists():
            return {
                "status": "ERROR",
                "risk_level": "UNKNOWN",
                "message": "Archivo validated_commit.json no encontrado."
            }

        try:
            with open(input_path, "r", encoding="utf-8") as f:
                validation_data = json.load(f)
        except Exception as e:
            return {
                "status": "ERROR",
                "risk_level": "UNKNOWN",
                "message": f"Error leyendo validated_commit.json: {str(e)}"
            }

        valid_commits = validation_data.get("valid_commits", [])
        if not valid_commits:
            return {
                "status": "WARNING",
                "risk_level": "UNKNOWN",
                "message": "No hay commits validados para analizar el riesgo."
            }

        # Tomamos el commit sugerido (recomendado) para analizar su riesgo
        # O si hay múltiples, podríamos agruparlos, pero evaluaremos el sugerido principal.
        recommended_commit = validation_data.get("recommended_commit") or valid_commits[0]
        commit_message = recommended_commit.get("message", "")
        
        commit_type, commit_scope = self._extract_type_and_scope(commit_message)
        
        # Calcular Score de Riesgo Base (0 a 5)
        risk_score = self.TYPE_RISK_MAP.get(commit_type, 2)  # Predeterminado a Medio si es desconocido
        
        reasons = [f"Tipo de commit '{commit_type}' detectado (Riesgo base: {risk_score}/5)."]
        
        if commit_scope:
            if any(crit in commit_scope.lower() for crit in self.CRITICAL_SCOPES):
                risk_score += 2
                reasons.append(f"El ámbito '{commit_scope}' está marcado como crítico (+2 puntos de riesgo).")
            else:
                reasons.append(f"El ámbito '{commit_scope}' no es crítico (+0 puntos).")
                
        # Analizar DB Impact Report
        db_impact_path = self.project_path / "db_impact_report.md"
        db_risk_level = "BAJO"
        
        if db_impact_path.exists():
            try:
                content = db_impact_path.read_text(encoding="utf-8")
                match = re.search(r"\*\*Nivel de Riesgo:\*\*\s*(Alto|Medio|Bajo)", content, re.IGNORECASE)
                if match:
                    db_risk_level = match.group(1).upper()
                    
                if db_risk_level == "ALTO":
                    risk_score += 3
                    reasons.append("Reporte de BD indica riesgo ALTO (+3 puntos).")
                elif db_risk_level == "MEDIO":
                    risk_score += 1
                    reasons.append("Reporte de BD indica riesgo MEDIO (+1 punto).")
                    
                if re.search(r"\*\*Migraciones Detectadas:\*\*\s*Sí", content, re.IGNORECASE):
                    reasons.append("Se detectaron migraciones de base de datos pendientes.")
                if re.search(r"\*\*Cambios en Modelos:\*\*\s*Sí", content, re.IGNORECASE):
                    reasons.append("Se detectaron cambios en los modelos ORM.")
            except Exception as e:
                reasons.append(f"Advertencia: No se pudo leer db_impact_report.md ({str(e)})")

        # Normalizar el score (máximo 5)
        risk_score = min(risk_score, 5)
        
        # Asignar Severidad
        if risk_score <= 1:
            risk_level = "BAJO"
            deployment_advice = "Despliegue seguro. Puede proceder con auto-merge o CI automatizado."
        elif risk_score <= 3:
            risk_level = "MEDIO"
            deployment_advice = "Se recomienda ejecutar tests completos antes de fusionar en produción."
        else:
            risk_level = "ALTO"
            deployment_advice = "Requiere revisión de código manual obligatoria por un Arquitecto o Líder Técnico."

        return {
            "status": "SUCCESS",
            "risk_level": risk_level,
            "risk_score": risk_score,
            "analysis": {
                "commit_type": commit_type,
                "commit_scope": commit_scope,
                "reasons": reasons
            },
            "deployment_advice": deployment_advice
        }

    def run(self, output_file: str = "risk_level.json") -> dict:
        """Ejecuta el agente y guarda el resultado en un archivo JSON."""
        result = self.analyze()
        output_path = self.project_path / output_file
        
        try:
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(result, f, indent=4)
        except Exception as e:
            result["status"] = "ERROR"
            result["message"] = f"Error guardando output file: {str(e)}"
            
        return result

if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    
    agent = RiskAnalyzerAgent(path)
    result = agent.run()
    
    print(json.dumps(result, indent=4))
