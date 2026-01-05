import gradio as gr
from app.infrastructure.pipeline import process_message_pipeline, make_download_url

def create_gradio_app():
    with gr.Blocks() as gradio_app:

        gr.ChatInterface(
            fn=gradio_process_message,
            title="IA Secretaria Chatbot",
            description="Chatbot para asistir en la gestión de cotizaciones utilizando IA."
        )

    return gradio_app

def gradio_process_message(message: str, history: str) -> str:

    model_name = "gemini-3-flash-preview"
    temp = None

    response = process_message_pipeline(message,
                                        model_name,
                                        temp,
                                        True)

    return (f"[URL visualización]({response}),"
            f" [URL descarga]({make_download_url(response)})"
            f" [URL descarga docx]"
            f"({make_download_url(response.replace('pdf', 'docx'))})"
            f"UwU/")