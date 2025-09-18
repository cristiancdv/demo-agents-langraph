from typing import TypedDict
from typing import Annotated
import operator


class LangGraphState(TypedDict):
    state: dict
    prompts: Annotated[list, operator.add]
    responses: Annotated[list, operator.add]
    eval_results: Annotated[list, operator.add]
    data: dict
    text_extracted: str
    initial_path: str
    last_prompt: str
    last_response: str
