import json
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

AI_API_KEY = os.getenv("AI_API_KEY", "").strip()
AI_API_URL = os.getenv("AI_API_URL", "https://api.openai.com/v1/chat/completions").strip()
AI_MODEL = os.getenv("AI_MODEL", "gpt-4o-mini").strip()


def _respaldo_qa(requisito: str, idioma: str, formato: str) -> dict:
    base = requisito.strip().replace("\n", " ")[:100]
    es_en = idioma == "en"
    es_gherkin = formato == "gherkin"

    pasos_pos = (
        ["Given valid input data", f"When testing: {base}", "Then the expected result occurs"]
        if (es_en and es_gherkin)
        else ["Dado datos válidos", f"Cuando se prueba: {base}", "Entonces funciona como se espera"]
        if es_gherkin
        else ["1. Preparar datos válidos.", f"2. Ejecutar: {base}.", "3. Verificar respuesta exitosa."]
    )
    pasos_neg = (
        ["Given invalid or missing data", "When the action is submitted", "Then an error is returned"]
        if (es_en and es_gherkin)
        else ["Dado datos inválidos o faltantes", "Cuando se envía la acción", "Entonces se rechaza con error"]
        if es_gherkin
        else ["1. Ingresar datos inválidos o vacíos.", "2. Intentar ejecutar la acción.", "3. Verificar bloqueo o error."]
    )

    return {
        "resumen_requisito": f"QA: {base}",
        "casos_positivos": [
            {
                "id": "CP-POS-01",
                "titulo": "Happy path" if es_en else "Flujo principal válido",
                "tipo": "positivo",
                "precondiciones": ["Entorno activo y datos válidos"],
                "pasos": pasos_pos,
                "resultado_esperado": "Operación completada sin errores.",
            }
        ],
        "casos_negativos": [
            {
                "id": "CP-NEG-01",
                "titulo": "Invalid input / error handling" if es_en else "Datos inválidos o faltantes",
                "tipo": "negativo",
                "precondiciones": ["Entorno activo"],
                "pasos": pasos_neg,
                "resultado_esperado": "El sistema rechaza la entrada y muestra un error claro.",
            }
        ],
    }


async def generar_casos_con_ia(requisito: str, idioma: str = "es", formato: str = "estandar") -> dict:
    if not AI_API_KEY:
        return _respaldo_qa(requisito, idioma, formato)

    prompt = (
        f"Genera casos de prueba QA (positivos y negativos) en '{idioma}' con formato '{formato}' "
        f"en JSON con claves 'resumen_requisito', 'casos_positivos' y 'casos_negativos' "
        f"(cada caso con id, titulo, tipo, precondiciones, pasos, resultado_esperado). Requisito: {requisito}"
    )
    try:
        async with httpx.AsyncClient(timeout=20.0) as client:
            r = await client.post(
                AI_API_URL,
                headers={"Authorization": f"Bearer {AI_API_KEY}", "Content-Type": "application/json"},
                json={"model": AI_MODEL, "messages": [{"role": "user", "content": prompt}], "temperature": 0.2},
            )
            r.raise_for_status()
            texto = r.json()["choices"][0]["message"]["content"].strip().removeprefix("```json").removesuffix("```").strip()
            data = json.loads(texto)
            if "casos_positivos" in data and "casos_negativos" in data:
                data.setdefault("resumen_requisito", requisito[:100])
                return data
    except Exception:
        pass

    return _respaldo_qa(requisito, idioma, formato)