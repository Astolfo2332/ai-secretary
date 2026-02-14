from pydantic import BaseModel, Field

class QuoteItem(BaseModel):
    cantidad: int = Field(..., description="Cantidad de ítem cotizados")
    precio_unitario: float = Field(..., description="Precio unitario del ítem cotizado")
    material: str = Field(..., description="Material o servicio cotizado")


class Quote(BaseModel):
    titulo: str = Field(..., description="Titulo de la cotización. Debe iniciar con la palabra Cotización")
    persona: str = Field(..., description="Nombre de la persona o empresa a la que se dirige la cotización")
    descripcion: str = Field(..., description="Descripción detallada de la cotización")
    tabla_precios: list[QuoteItem] = Field(..., description="Tabla de precios asociada a la cotización")
    notas: list[str] = Field(..., description="Notas adicionales sobre la cotización")