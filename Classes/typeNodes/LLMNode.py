from settings.openAI import OpenAIClient


class LLMNode:
    def __init__(self, State: dict, prompt: str) -> None:
        self.State = State
        self.prompt = prompt

    def execute(self):
        try:
            # Si es diccionario y tiene 'prompt', usamos ese valor
            response = OpenAIClient().complete(self.prompt)
            return {"responses": [response], "last_response": response}
        except Exception as e:
            print(f"Error en nodo LLM: {e}")
            # Devolver diccionario con lista vacía en caso de error
            return {"responses": [], "last_response": None}
