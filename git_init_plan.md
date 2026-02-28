# Git Initialization Advisor Plan (Git-Init-Advisor)

**Agente Responsable**: Git-Init-Advisor
**Rol**: Sugerir inicialización de repositorio y estructuras base de exclusión de archivos.

## Objetivo
Generar instrucciones seguras paso a paso para la inicialización correcta de un nuevo repositorio Git (`git init`), junto con una plantilla consolidada y recomendada del archivo `.gitignore` adecuada para proyectos de este asistente de despliegue.

## Dependencias y Ejecución
- **Dependencias**: Git-Detector (evalúa si existe el directorio `.git`).
- **Modo de Ejecución**: **Condicional** (Solo se ejecuta si el repositorio no está inicializado según el reporte del Git-Detector).

## Entradas (Inputs)
- `git_status.json`: Reporte de estado emitido por el `Git-Detector`. Provee contexto de la carpeta actual (lista de archivos y estructura general) para adaptar o justificar el `.gitignore`.

## Salidas (Outputs)
- `git_init_plan.md`: Este documento que actúa como guía para el usuario.
- (Opcional) Creación automática del archivo `.gitignore` adaptado al análisis si el usuario lo aprueba interactuando con la CLI.

---

## 🛡️ Plantilla Recomendada de `.gitignore`
Esta plantilla previene la fuga accidental de secretos, configuraciones de entorno y evita versionar archivos pesados generados dinámicamente:

```gitignore
### Python & Virtual Environments ###
# Archivos de la máquina virtual de Python
__pycache__/
*.py[cod]
*$py.class

# Entornos virtuales
venv/
.venv/
env/
ENV/

# Construcción y empaquetado
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
*.egg-info/
.installed.cfg

### Seguridad & Secretos (CRÍTICO) ###
.env
.env.*
.env.local
.env.development.local
.env.test.local
.env.production.local
*.pem
*.key
*.cert
*.p12
secrets.json
auth.json
credentials.xml

### Herramientas del Asistente IA (AI Deploy Bot) ###
# Logs generados por las acciones de auditoría
logs/
*.log
/audit_logs/

### Bases de Datos Locales ###
*.sqlite
*.sqlite3
*.db

### Editores de Código e IDEs ###
.vscode/
.idea/
*.swp
*.swo
.DS_Store
Thumbs.db

### Frontend / Node.js (Si hay interfaz web asociada) ###
node_modules/
.npm/
npm-debug.log
yarn-error.log
yarn-debug.log
```

## ⚙️ Instrucciones de Ejecución Segura
A continuación, se detalla el flujo de inicialización que el CLI sugerirá (o ejecutará bajo aprobación):

1. **Inicialización Base**:
   Se prepara el repositorio de forma segura.
   ```bash
   git init
   ```

2. **Aplicación del `.gitignore` (Paso Cero)**:
   Antes de rastrear (`git add`) cualquier archivo, nos aseguramos de que el archivo `.gitignore` sea creado y guardado.
   *(El asistente puede generar e inyectar automáticamente este contenido basado en la plantilla).*

3. **Verificación Estricta**:
   Revisar qué archivos están listos para agregarse. El usuario debe comprobar que `.env` u otros archivos sensibles no aparezcan listados en verde.
   ```bash
   git status
   ```

4. **El Primer Commit Defensivo**:
   Se ancla la estructura de ignorados como el inicio absoluto de la historia.
   ```bash
   git add .gitignore
   git commit -m "chore: inicializar repositorio y establecer políticas de gitignore"
   ```

## 🔄 Conexión en el Flujo
Una vez completado el plan de inicialización y asegurado el `.gitignore`, el control regresa al **Git-Detector** (para re-evaluar el estado con los archivos ya ignorados correctamente) o se pasa al **Repository Scanner Agent** para analizar el resto del código útil disponible para el despliegue a revisión.
