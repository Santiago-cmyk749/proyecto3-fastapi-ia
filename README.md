# Generador de Casos de Prueba (QA) - API REST

API desarrollada con FastAPI y Pydantic que recibe una historia de usuario o requisito funcional y genera automáticamente escenarios de prueba positivos y negativos.

## Estructura del proyecto

- `app/main.py`: Endpoints principales (`GET /health` y `POST /generar-casos-prueba`).
- `app/schemas.py`: Modelos de validación de entrada y salida con Pydantic.
- `app/ai_service.py`: Lógica de generación de casos de prueba (con modo IA y respaldo automático).
- `requirements.txt`: Dependencias necesarias.

## Cómo ejecutar el proyecto

1. Crear y activar el entorno virtual:
   - En Git Bash:
     ```bash
     python -m venv venv
     source venv/Scripts/activate
     ```
   - En PowerShell:
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
   Configurar variables de entorno:
Crea un archivo .env (excluido del repositorio) con las variables requeridas para el modo IA; si no se configura, el servicio funciona con su respaldo automático.

Iniciar el servidor:

uvicorn app.main:app --reload

Abrir la documentación interactiva en el navegador: http://127.0.0.1:8000/docs
## Ejemplo de uso (POST /generar-casos-prueba)
Enviar un cuerpo JSON con el campo "requisito":

```json
{
"requisito": "Como usuario registrado, quiero iniciar sesión con mi correo electrónico y contraseña para acceder a mi panel personal. Criterios de aceptación: el correo debe tener un formato válido, la contraseña debe tener al menos 8 caracteres y, tras 3 intentos fallidos consecutivos, la cuenta debe bloquearse temporalmente durante 15 minutos."
}
```