from fastapi import FastAPI

from app.infrastructure.api import router
from app.infrastructure.gradio_app import create_gradio_app
from gradio import mount_gradio_app

from dotenv import load_dotenv

def create_application():
    app = FastAPI(
        title="IA Secretaria API para cotizaciones",
        description="API para gestionar cotizaciones utilizando IA",
        version="1.0.0"
    )

    print("[INFO] loading environment variables...")
    load_dotenv()

    print("[INFO] loading application...")
    app.include_router(router)

    print("[INFO] loading gradio app...")
    gradio_app = create_gradio_app()

    app = mount_gradio_app(app, gradio_app, path="/chatbot")

    return app

