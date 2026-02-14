import gradio as gr
from app.infrastructure.pipeline import process_message_pipeline, make_download_url
from app.application.utils.gradio_utils.deterministic_flow import is_confirmation
from app.application.utils.extraction_process import clean_extracted_text

def create_gradio_app():
    with gr.Blocks() as gradio_app:

        state = gr.State(
            {
                "pending_messages": None,
                "awaiting_confirmation": False
            }
        )

        gr.ChatInterface(
            fn=gradio_process_message,
            additional_inputs=[state],
            additional_outputs=[state],
            title="IA Secretaria Chatbot",
            description="Chatbot para asistir en la gestión de cotizaciones utilizando IA."
        )

    return gradio_app

def gradio_process_message(message: str, history: str, state:dict) -> tuple[str, dict]:

    if not state['awaiting_confirmation']:
        return clean_and_respond(message, state)

    if is_confirmation(message):
        model_name = "gemini-3-flash-preview"
        temp = None
        original_message = state['pending_messages']
        response = process_message_pipeline(original_message,
                                            model_name,
                                            temp,
                                            False
                                            )

        state['awaiting_confirmation'] = False
        state['pending_messages'] = None

        return (f"[URL visualización]({response}),"
                f" [URL descarga]({make_download_url(response)})"
                f" [URL descarga docx]"
                f"({make_download_url(response.replace('pdf', 'docx'))})"
                f" UwU/"), state
    else:
        state['awaiting_confirmation'] = False
        state['pending_messages'] = None
        return ("Operación cancelada. Si deseas extraer información de otro mensaje,"
                "por favor envíalo nuevamente. OwO"), state

def clean_and_respond(message: str, state:dict) -> tuple[str, dict]:
    clean = clean_extracted_text(message)
    state['pending_messages'] = clean
    state['awaiting_confirmation'] = True
    return ("He extraído la siguiente información de tu mensaje owo:\n\n"
            f"{clean}\n\n"
            "¿Deseas proceder con esta información? Por favor, responde 'sí' para confirmar"
            f" o 'no' para cancelar. OwO"), state