from Classes.typeNodes.ConditionalNode import ConditionalNode
from Classes.typeNodes.LLMNode import LLMNode
from Classes.typeNodes.PromptNode import PromptNode
from Classes.typeNodes.ExtractOCRNode import ExtractOCRNode
from Classes.typeNodes.FormatingNode import FormatingNode


class CreateNodes:
    def __init__(
        self,
        node,
        validations: dict,
        descriptions: dict,
    ):
        """inicializacion de nodo"""
        self.node = node
        self.validations = validations
        self.descriptions = descriptions

    def __call__(self, State: dict):
        match self.node.type:
            case "prompt":
                return PromptNode(
                    State,
                    self.node.prompt_id,
                    self.validations,
                    self.descriptions,
                ).execute()
            case "llm":
                if "prompts" not in State or not State["prompts"]:
                    print(
                        "Error: No hay prompts previos en el estado para el nodo LLM."
                    )
                    return None
                return LLMNode(State, State["prompts"][-1]).execute()
            case "condition":
                return ConditionalNode(self.node.expression).execute(State)
            case "extract_ocr":
                return ExtractOCRNode(State, State.get("initial_path")).execute()
            case "formating":
                return FormatingNode(State, self.node).execute()
            case _:
                print(f"Tipo de nodo no soportado: {self.node.type}")
                return None

    def _handle_input(self, data):
        return
