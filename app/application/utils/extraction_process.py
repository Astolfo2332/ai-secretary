from app.application.utils.llms.google_genai import GoogleExtractor
from app.domain.quote_structure import Quote


def extract_quote_data(text: str, model_name:str, temperature:float=0.0, clean:bool=True):
    google_extractor = GoogleExtractor(model_name, temperature)

    if clean:
        text = clean_extracted_text(text)

    response = google_extractor.generate_extraction(text, Quote)
    return response

def clean_extracted_text(text: str) -> str:
    data = text.split("\n")
    cleaned_lines = [line.split(":")[-1] for line in data]
    cleaned_text = "\n".join(cleaned_lines)

    return cleaned_text