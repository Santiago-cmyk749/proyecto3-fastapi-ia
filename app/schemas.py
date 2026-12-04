from typing import Literal
from pydantic import BaseModel, Field


class SolicitudCasosPrueba(BaseModel):
    requisito: str = Field(
        ...,
        min_length=15,
        max_length=3000,
        description="Historia de usuario o descripción funcional del software a probar",
    )
    idioma: str = Field(
        default="es",
        pattern="^(es|en)$",
        description="Idioma de salida: 'es' o 'en'",
    )
    formato: Literal["estandar", "gherkin"] = Field(
        default="estandar",
        description="Formato de los pasos listos para ejecutar",
    )


class CasoPrueba(BaseModel):
    id: str = Field(..., description="Identificador del caso, ej. CP-POS-01 o CP-NEG-01")
    titulo: str = Field(..., description="Nombre corto y claro del escenario")
    tipo: Literal["positivo", "negativo"] = Field(
        ..., description="Escenario positivo (camino feliz) o negativo (error/límite)"
    )
    precondiciones: list[str] = Field(
        default_factory=list,
        description="Estado inicial o datos necesarios antes de ejecutar",
    )
    pasos: list[str] = Field(
        ...,
        min_length=1,
        description="Pasos concretos listos para ejecutar",
    )
    resultado_esperado: str = Field(
        ...,
        description="Resultado verificable que debe ocurrir al ejecutar el caso",
    )


class RespuestaCasosPrueba(BaseModel):
    exito: bool
    resumen_requisito: str
    casos_positivos: list[CasoPrueba]
    casos_negativos: list[CasoPrueba]
