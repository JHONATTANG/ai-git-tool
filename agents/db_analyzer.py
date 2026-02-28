import json
import os
from typing import Dict, Any

class DBImpactAnalyzer:
    """
    Agente 8: DB-Impact-Analyzer
    Rol: Detectar impacto en base de datos
    Dependencias: Project-Scanner
    Modo de Ejecución: Paralelo
    """

    def __init__(self, project_path: str):
        self.project_path = project_path
        self.system_prompt = self._load_system_prompt()

    def _load_system_prompt(self) -> str:
        return """
        Eres el agente DB-Impact-Analyzer.
        Tu objetivo es analizar la estructura del proyecto y los archivos modificados
        para identificar cambios en bases de datos, migraciones (ej. Alembic, Prisma, Flyway),
        cambios en modelos ORM y evaluar el riesgo de esquema.
        
        Debes generar un reporte en formato Markdown.
        """

    def run(self, project_structure_path: str, diffs_path: str = None) -> str:
        """
        Ejecuta el análisis leyendo la estructura del proyecto (y opcionalmente diffs)
        para generar el db_impact_report.md.
        """
        print("[DB-Impact-Analyzer] Iniciando análisis de impacto en base de datos...")
        
        # 1. Leer entradas
        try:
            with open(project_structure_path, 'r', encoding='utf-8') as f:
                project_structure = json.load(f)
        except FileNotFoundError:
            print(f"Error: No se encontró el archivo {project_structure_path}")
            return None

        # 2. Lógica de detección (Simulación o llamada a LLM)
        # Aquí se analizarían rutas buscando 'migrations', 'models', 'schema.prisma', etc.
        report = self._generate_report(project_structure)

        # 3. Guardar salida
        output_path = os.path.join(self.project_path, "db_impact_report.md")
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(report)
            
        print(f"[DB-Impact-Analyzer] Reporte generado exitosamente en: {output_path}")
        return output_path

    def _generate_report(self, project_structure: Dict[str, Any]) -> str:
        """
        Genera el contenido del db_impact_report.md estructurado.
        """
        # Creando un reporte en base a estructura. En la vida real, un LLM evaluaría los diffs.
        return """# 🗄️ Reporte de Impacto en Base de Datos (DB Impact Report)

## 📊 Resumen de Impacto
- **Nivel de Riesgo:** Medio
- **Migraciones Detectadas:** Sí
- **Cambios en Modelos:** Sí

## 🔍 Análisis de Migraciones
Se han detectado posibles archivos de migración o esquemas modificados en la estructura del proyecto.
- `schema.sql` (modificado)
- `migrations/V1.2__add_users_table.sql` (nuevo)

## 🏢 Cambios en Modelos (ORM)
Los siguientes modelos han sufrido alteraciones en sus atributos, lo que puede requerir sincronización de esquema:
- Modelo `User` (se añadió columna `last_login`)

## ⚠️ Riesgos de Esquema (Schema Risks)
1. **Riesgo de Bloqueo (Locks):** Añadir índices a tablas muy grandes puede bloquear la tabla temporalmente en ciertos motores.
2. **Pérdida de Datos:** No se detectan sentencias `DROP COLUMN` explícitas, riesgo bajo de pérdida destructiva.

---
*Generado automáticamente por DB-Impact-Analyzer*
"""

if __name__ == "__main__":
    # Prueba del agente
    analyzer = DBImpactAnalyzer(project_path=".")
    # Suponiendo que project_structure.json fue generado previamente
    # analyzer.run("project_structure.json")
