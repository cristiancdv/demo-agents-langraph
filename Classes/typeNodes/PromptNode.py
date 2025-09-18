from Classes.CreatePrompts import CreatePrompts


class PromptNode:
    def __init__(
        self, State: dict, prompt_id: str, validations: dict, descriptions: dict
    ) -> None:
        self.State = State
        self.prompt_id = prompt_id
        self.validations = validations
        self.descriptions = descriptions

    def execute(self):
        """Ejecuta los nodos y construye los prompts."""
        prompt = CreatePrompts(
            self.prompt_id,
            self.validations,
            self.descriptions,
            self.State,
        ).construct_prompt()

        return {"prompts": [prompt], "last_prompt": prompt}
