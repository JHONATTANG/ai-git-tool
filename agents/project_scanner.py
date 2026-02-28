import os
import json
from pathlib import Path
from collections import defaultdict

class ProjectScannerAgent:
    """
    Agente: Project-Scanner
    Rol: Analizar la estructura del proyecto.
    Objetivo: Detectar lenguajes, frameworks, archivos críticos y posibles módulos (frontend, backend, db).
    Modo de Ejecución: Paralelo
    Limitaciones: Funcionar aunque no exista Git.
    """

    # Definiciones estáticas para la detección
    EXTENSIONS_MAP = {
        '.py': 'Python',
        '.js': 'JavaScript',
        '.jsx': 'React/JavaScript',
        '.ts': 'TypeScript',
        '.tsx': 'React/TypeScript',
        '.html': 'HTML',
        '.css': 'CSS',
        '.scss': 'Sass',
        '.java': 'Java',
        '.c': 'C',
        '.cpp': 'C++',
        '.cs': 'C#',
        '.php': 'PHP',
        '.rb': 'Ruby',
        '.go': 'Go',
        '.rs': 'Rust',
        '.sh': 'Shell Script',
        '.md': 'Markdown',
        '.yaml': 'YAML',
        '.yml': 'YAML',
        '.json': 'JSON',
        '.xml': 'XML',
        '.sql': 'SQL',
        '.vue': 'Vue.js',
        '.svelte': 'Svelte'
    }

    CRITICAL_FILES = [
        'Dockerfile',
        'docker-compose.yml',
        'docker-compose.yaml',
        'Jenkinsfile',
        '.gitlab-ci.yml',
        '.github',
        '.gitignore',
        '.env.example',
        'Makefile',
        'README.md',
        'LICENSE'
    ]

    MODULE_INDICATORS = {
        'frontend': ['frontend', 'client', 'web', 'ui', 'app', 'views', 'public', 'src/app', 'src/views'],
        'backend': ['backend', 'server', 'api', 'core', 'services', 'src/api', 'src/server'],
        'database': ['db', 'database', 'migrations', 'models', 'prisma', 'schema']
    }

    FRAMEWORK_INDICATORS = {
        'package.json': ['npm', 'node.js', 'react', 'angular', 'vue', 'express', 'next'],
        'requirements.txt': ['python', 'django', 'flask', 'fastapi'],
        'Pipfile': ['python', 'pipenv'],
        'pyproject.toml': ['python', 'poetry'],
        'pom.xml': ['java', 'maven', 'spring'],
        'build.gradle': ['java', 'gradle', 'spring'],
        'composer.json': ['php', 'composer', 'laravel', 'symfony'],
        'Gemfile': ['ruby', 'bundler', 'rails'],
        'go.mod': ['go']
    }

    IGNORE_DIRS = {'.git', 'node_modules', 'venv', '.venv', 'env', '.env', '__pycache__', 'dist', 'build', 'out', 'target'}

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()

    def scan(self) -> dict:
        """Realiza el escaneo completo del proyecto."""
        
        language_counts = defaultdict(int)
        critical_files_found = []
        modules_found = defaultdict(list)
        framework_files_found = []
        
        for root, dirs, files in os.walk(self.project_path):
            # Ignorar directorios no deseados (modifica la lista in-place para que os.walk no entre en ellos)
            dirs[:] = [d for d in dirs if d not in self.IGNORE_DIRS]
            
            relative_root = Path(root).relative_to(self.project_path)
            
            # 1. Detección de Módulos (Carpetas)
            for d in dirs:
                # Normalizamos la ruta relativa para buscar en MODULE_INDICATORS
                # por ejemplo 'src/api' en lugar de solo 'api' si está anidado
                dir_path = (relative_root / d).as_posix()
                dir_name = d.lower()
                
                for mod_type, indicators in self.MODULE_INDICATORS.items():
                    if dir_name in indicators or dir_path in indicators:
                        modules_found[mod_type].append(dir_path)

            # Escaneo de Archivos en el directorio actual
            for file in files:
                file_path = Path(root) / file
                relative_file_path = file_path.relative_to(self.project_path).as_posix()
                
                # 2. Detección de Archivos Críticos
                # Evaluamos de forma exacta o por prefijo (ej. docker-compose)
                for crit in self.CRITICAL_FILES:
                    if file == crit or file.startswith(crit):
                         if relative_file_path not in critical_files_found:
                             critical_files_found.append(relative_file_path)

                # 3. Detección de Frameworks/Ecosistemas
                if file in self.FRAMEWORK_INDICATORS:
                     framework_files_found.append(relative_file_path)

                # 4. Detección de Lenguajes
                ext = file_path.suffix.lower()
                if ext in self.EXTENSIONS_MAP:
                    lang = self.EXTENSIONS_MAP[ext]
                    language_counts[lang] += 1
                elif file_path.name.lower() in ['dockerfile', 'makefile']:
                     language_counts[file_path.name.capitalize()] += 1

        # Calcular porcentajes aproximados de lenguajes (basado en conteo de archivos, no líneas de código)
        total_tracked_files = sum(language_counts.values())
        languages_percentage = {}
        if total_tracked_files > 0:
            for lang, count in language_counts.items():
                languages_percentage[lang] = round((count / total_tracked_files) * 100, 2)
                
        # Ordenar lenguajes por mayor porcentaje
        languages_sorted = dict(sorted(languages_percentage.items(), key=lambda item: item[1], reverse=True))

        return {
            "status": "SUCCESS",
            "project_path": str(self.project_path),
            "languages": languages_sorted,
            "framework_files_detected": framework_files_found,
            "critical_files": critical_files_found,
            "detected_modules": dict(modules_found)
        }

    def _generate_markdown_summary(self, data: dict, output_path: Path):
        """Genera el reporte summary.md basado en los datos escaneados."""
        md_content = f"# Resumen de Análisis de Proyecto\n\n"
        md_content += f"**Ruta del Proyecto:** `{data['project_path']}`\n\n"
        
        md_content += f"## 📊 Lenguajes Detectados\n\n"
        if data['languages']:
            for lang, pct in data['languages'].items():
                md_content += f"- **{lang}**: {pct}%\n"
        else:
            md_content += "*No se detectaron lenguajes reconocidos.*\n"
            
        md_content += f"\n## 🧱 Posibles Módulos\n\n"
        has_modules = False
        for mod_type, paths in data['detected_modules'].items():
            if paths:
                has_modules = True
                md_content += f"- **{mod_type.capitalize()}**: `{', '.join(paths)}`\n"
        if not has_modules:
            md_content += "*No se identificaron carpetas claras de módulos (frontend, backend, db).*\n"

        md_content += f"\n## 📦 Archivos de Frameworks/Dependencias\n\n"
        if data['framework_files_detected']:
            for fw in data['framework_files_detected']:
                md_content += f"- `{fw}`\n"
        else:
             md_content += "*No se encontraron archivos comunes de dependencias (package.json, requirements.txt, etc).*\n"

        md_content += f"\n## ⚠️ Archivos Críticos\n\n"
        if data['critical_files']:
             for cf in data['critical_files']:
                 md_content += f"- `{cf}`\n"
        else:
             md_content += "*No se hallaron archivos críticos en este escaneo.*\n"

        try:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(md_content)
        except Exception as e:
            print(f"Error escribiendo {output_path}: {e}")

    def run(self, json_output_file: str = "project_structure.json", md_output_file: str = "summary.md") -> dict:
        """Ejecuta el escaneo y guarda los reportes. Retorna el diccionario de resultados."""
        result = self.scan()
        
        json_path = self.project_path / json_output_file
        md_path = self.project_path / md_output_file
        
        # Generar project_structure.json
        try:
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(result, f, indent=4)
        except Exception as e:
            result["error"] = f"Failed to write JSON output: {str(e)}"
            
        # Generar summary.md
        self._generate_markdown_summary(result, md_path)
            
        return result

if __name__ == "__main__":
    import sys
    
    # Permitir inyección de ruta vía CLI
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = "."
        
    scanner = ProjectScannerAgent(path)
    result = scanner.run()
    # Imprimir en consola para que System-Orchestrator lo capture por stdout si es necesario
    print(json.dumps(result, indent=4))
