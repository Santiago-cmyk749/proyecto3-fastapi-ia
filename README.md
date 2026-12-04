# Generador de Casos de Prueba (QA) - API REST

API desarrollada con FastAPI y Pydantic que recibe una historia de usuario o requisito funcional y genera automáticamente escenarios de prueba positivos y negativos.

## Estructura del proyecto

- `app/main.py`: Endpoints principales (`GET /health` y `POST /generar-casos-prueba`).
- `app/schemas.py`: Modelos de validación de entrada y salida con Pydantic.
- `app/ai_service.py`: Lógica de generación de casos de prueba (con modo IA y respaldo automático).
- `requirements.txt`: Dependencias necesarias.

## Cómo ejecutar el proyecto

1. Activar el entorno virtual:
   - En Git Bash: `source venv/Scripts/activate`
   - En PowerShell: `.\venv\Scripts\Activate.ps1`
2. Instalar dependencias:
   `pip install -r requirements.txt`
3. Iniciar el servidor:
   `uvicorn app.main:app --reload`
4. Abrir en el navegador:
   `http://127.0.0.1:8000/docs`