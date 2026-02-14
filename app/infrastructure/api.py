import os
import uuid
import requests
from fastapi import APIRouter, HTTPException
from app.domain.api_models import MsRequestChat
from app.infrastructure.pipeline import process_message_pipeline, make_download_url
from fastapi.responses import StreamingResponse

router = APIRouter(
    prefix="/api",
    tags=["api"],
)

@router.post("/process")
def process_messages(body: MsRequestChat):
    """
    Procesa un mensaje utilizando el modelo especificado. Para obtener una respuesta en pdf.
    Si no se envia la temperatura se usa la recomendada del modelo
    Si no se envia el modelo se usa el gemini-3-flash-preview

    Actualmente, solo soporta modelos de google.

    el flag clean es solo si se copia texto de whatsapp, solo toma los campos luego de ":" entre cada salto de línea.

    :param body: Mensaje y modelo para procesar
    :return: Un diccionario con la respuesta procesada
    """
    response = process_message_pipeline(body.message,
                                        body.model_name,
                                        body.temp,
                                        body.clean)
    return {
        "visualization_url": response,
        "download_url": make_download_url(response),
        "doc_download_url": make_download_url(response.replace("pdf", "docx"))
    }

@router.get("/download")
def download_from_url(pdf: str):
    """
    Descarga un archivo desde una URL proporcionada.

    :param url: URL del archivo a descargar
    :return: Contenido del archivo descargado
    """
    if not pdf.endswith(".pdf") and not pdf.endswith(".docx"):
        raise HTTPException(status_code=400, detail="Invalid file type. Only PDF, docx files are allowed.")

    pdf = os.getenv("INTER_DOWNLOAD_SERVER") + pdf
    response = requests.get(pdf, stream=True)
    response.raise_for_status()

    return StreamingResponse(
        response.iter_content(chunk_size=8192),
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename={uuid.uuid4()}.{pdf.split('.')[-1]}"}
    )