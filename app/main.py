from fastapi import FastAPI, HTTPException
from app.ai_service import generar_casos_con_ia
from app.schemas import CasoPrueba, RespuestaCasosPrueba, SolicitudCasosPrueba

app = FastAPI(
    title="Generador de Casos de Prueba (QA)",
    version="1.0.0",
    description="API que recibe una historia de usuario o requisito y genera casos de prueba positivos y negativos.",
)


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "servicio": "qa-test-case-generator"}


@app.post("/generar-casos-prueba", response_model=RespuestaCasosPrueba)
async def generar_casos_prueba(solicitud: SolicitudCasosPrueba) -> RespuestaCasosPrueba:
    try:
        resultado = await generar_casos_con_ia(
            requisito=solicitud.requisito,
            idioma=solicitud.idioma,
            formato=solicitud.formato,
        )
        positivos = [CasoPrueba(**item) for item in resultado["casos_positivos"]]
        negativos = [CasoPrueba(**item) for item in resultado["casos_negativos"]]
        return RespuestaCasosPrueba(
            exito=True,
            resumen_requisito=resultado["resumen_requisito"],
            casos_positivos=positivos,
            casos_negativos=negativos,
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Error al generar casos de prueba: {exc}") from exc