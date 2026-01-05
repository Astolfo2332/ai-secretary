from pydantic import BaseModel


class BaseLLM:
    def __init__(self, model_name: str, temperature: float = 0.0):
        self.model_name: str = model_name
        self.temperature: float = temperature
        self.model = None
        self.model_structure = None
        self.structure=None

    def generate_extraction(self, content: str, structure) -> type[BaseModel]:
        raise NotImplementedError("Subclasses must implement this method")