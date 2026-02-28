import json
import os

def analyze_branches(git_status_path="git_status.json", output_path="branch_strategy.md"):
    """
    Lee el archivo git_status.json generado por Git-Detector
    y sugiere un flujo de ramas (main, develop, feature, hotfix, release).
    """
    if not os.path.exists(git_status_path):
        print(f"Error: No se encontró el archivo {git_status_path}")
        return

    try:
        with open(git_status_path, 'r', encoding='utf-8') as f:
            git_data = json.load(f)
    except Exception as e:
        print(f"Error al leer {git_status_path}: {e}")
        return

    # Si git no está presente, salir
    if not git_data.get("git_present", False):
        print("Git no está presente en el repositorio. Se omitirá el análisis de ramas.")
        return

    branches = git_data.get("branches", [])
    
    # Análisis de ramas existentes
    has_main = any(b in ["main", "master", "* main", "* master"] for b in branches)
    has_develop = any("develop" in b for b in branches)
    has_feature = any("feature/" in b for b in branches)
    has_hotfix = any("hotfix/" in b for b in branches)
    has_release = any("release/" in b for b in branches)

    # Limpiar asteriscos (rama activa) para la lista a mostrar
    clean_branches = [b.replace("* ", "").strip() for b in branches]

    recommendations = []

    if not has_main:
        recommendations.append("- **main**: Crítica. No se encontró la rama `main` (o `master`). Se recomienda crearla con el código de producción estable.")
    if not has_develop:
        recommendations.append("- **develop**: Faltante. Se recomienda crear una rama `develop` a partir de `main` para integrar el desarrollo en curso.")
    if not has_feature:
        recommendations.append("- **feature/**: No se detectaron ramas de características. Se recomienda crear ramas `feature/<nombre_funcionalidad>` a partir de `develop` para desarrollar nuevas funciones.")
    if not has_hotfix:
        recommendations.append("- **hotfix/**: No se detectaron ramas de parche. Estas ramas (`hotfix/<nombre_parche>`) deben crearse a partir de `main` para solucionar problemas urgentes en producción.")
    if not has_release:
        recommendations.append("- **release/**: No se detectaron ramas de lanzamiento. Se recomienda utilizar ramas `release/<version>` para preparar nuevos despliegues de la aplicación.")

    # Generación de reporte
    markdown_content = "# Análisis y Estrategia de Ramas\n\n"
    
    markdown_content += "## Ramas Detectadas\n"
    if clean_branches:
        for b in clean_branches:
            markdown_content += f"- `{b}`\n"
    else:
        markdown_content += "No se detectó ninguna rama local.\n"

    markdown_content += "\n## Recomendaciones (Git Flow Standard)\n"
    if not recommendations:
        markdown_content += "El repositorio parece estar siguiendo convenciones de nombres estándar (main, develop, feature, etc.). ¡Excelente!\n"
    else:
        markdown_content += "Para mejorar el flujo de trabajo, se recomiendan las siguientes acciones:\n\n"
        markdown_content += "\n".join(recommendations) + "\n"

    # Guardar reporte
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        print(f"Reporte de estrategia de ramas generado en: {output_path}")
    except Exception as e:
        print(f"Error al escribir {output_path}: {e}")

if __name__ == "__main__":
    # Permite ejecutarlo independientemente para pruebas
    analyze_branches()
