from langchain_core.messages import SystemMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.callbacks.manager import get_openai_callback
from pydantic import BaseModel

from app.application.utils.cost_manager.all_cost_manager import cost_manager
from app.application.utils.llms.base_model_llm import BaseLLM
from app.application.prompts.text_extraction import system_prompt, user_prompt

class GoogleExtractor(BaseLLM):
    def __init__(self, model_name: str = "gemini-3-flash-preview",
                 temperature: float = 0.0):
        super().__init__(model_name, temperature)
        if self.temperature is None:
            self.model = ChatGoogleGenerativeAI(
                model=model_name,
            )
        else:
            self.model = ChatGoogleGenerativeAI(
                model=model_name,
                temperature=temperature
            )

        self.cost_manager_name = model_name

    def generate_extraction(self, content: str, structure: type[BaseModel]):
        if self.structure != structure or self.model_structure is None:
            self.structure = structure
            self.model_structure = self.model.with_structured_output(structure)

        message = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt.format(texto_a_procesar=content))
        ]

        print("Generating extraction with Google GenAI...", self.model_name, self.temperature)
        with get_openai_callback() as cb:
            response = self.model_structure.invoke(message)

        cost = cost_manager.calculate_cost(
            self.cost_manager_name,
            cb.prompt_tokens,
            cb.completion_tokens
        )

        print("Cost Google GenAI:", cost)

        return response