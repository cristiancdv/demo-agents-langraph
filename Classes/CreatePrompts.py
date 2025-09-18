import re
from repositories.CrudPrompts import CrudPrompts


class CreatePrompts:

    def __init__(self, prompt_id, validations, descriptions, State):
        self.prompt_skeleton = CrudPrompts().get_by(id=prompt_id)
        self.validations = validations
        self.descriptions = descriptions
        self.state = State

    def construct_prompt(self):
        """Genera el prompt en base a los datos inyectados."""
        prompt_text = self.prompt_skeleton.prompt
        matches = re.findall(
            r"\{\{(descripcion|estado|validacion)\.([a-zA-Z0-9_]+)\}\}", prompt_text
        )

        for type_, name in matches:
            string_to_replace = f"{{{{{type_}.{name}}}}}"

            if type_ == "descripcion":
                replace = next(
                    (desc.content for desc in self.descriptions if desc.name == name),
                    string_to_replace,
                )
            elif type_ == "estado":
                replace = self.state.get(name, string_to_replace)
                replace = str(replace)
            elif type_ == "validacion":
                replace = next(
                    (valid.rules for valid in self.validations if valid.name == name),
                    string_to_replace,
                )
            else:
                replace = string_to_replace

            prompt_text = prompt_text.replace(string_to_replace, replace)

        return prompt_text
