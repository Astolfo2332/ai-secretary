from pydantic import BaseModel, Field

class MsRequestChat(BaseModel):
    message: str = Field(..., description="Mensaje del usuario para el chatbot.")
    model_name: str = Field("gemini-3-flash-preview", description="Nombre del modelo de lenguaje a utilizar.")
    temp: float = Field(None, description="Temperatura para la generación de texto.")
    clean: bool = Field(False, description="Indica si se debe limpiar el mensaje antes de procesarlo.")