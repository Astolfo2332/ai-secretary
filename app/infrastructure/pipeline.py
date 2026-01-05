import os

from app.application.utils.extraction_process import extract_quote_data
from app.application.utils.generate_doc import generate_document_from_quote
from app.application.utils.pdf_and_serve import convert_pdf_and_get_url
from app.domain.quote_structure import Quote


def process_message_pipeline(message: str, model_name: str, temp: float, clean=False) -> str:

    #Paso 1: extracción de intenciones a partir del mensaje base

    quote_data = extract_quote_data(message, model_name, temp, clean)

    # save_quote_data(quote_data)
    # quote_data = load_quote_data()

    #Paso 2: Estructuración y generación del documento.

    doc_data = generate_document_from_quote(quote_data)

    #Paso 3: organización del mensaje en un .doc que se puede guardar en drive.

    #Paso 4: devolver los bits de pdf para su reconstrucción o descarga en el cliente.

    url_download = convert_pdf_and_get_url(doc_data)

    return url_download

def make_download_url(url: str) -> str:

    url = os.getenv("DOWNLOAD_SERVER") + url.split("/")[-1]

    return url


def save_quote_data(quote_data) -> None:
    import json
    main = os.getcwd().split("app")[0]
    quote_data = quote_data.model_dump()
    with open(os.path.join(main, "evaluator", "quote_data.json"), "w") as f:
        json.dump(quote_data, f, indent=4)

def load_quote_data():
    import json
    main = os.getcwd().split("app")[0]
    with open(os.path.join(main, "evaluator", "quote_data.json"), "r") as f:
        quote_data = json.load(f)

    quote_data = Quote(**quote_data)

    return quote_data

if __name__ == "__main__":
    from dotenv import load_dotenv
    import os

    load_dotenv()
    main = os.getcwd().split("app")[0]

    with open(os.path.join(main, "evaluator", "test_1.txt"), "r") as f:
        message = f.read()

    process_message_pipeline(message, "gemini-3-flash-preview", None)
