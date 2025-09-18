from openai import OpenAI

from settings.settings import (
    OPENAI_API_KEY,
    OPENAI_MAX_TOKENS,
    OPENAI_MODEL_NAME,
    OPENAI_TEMP,
)


class OpenAIClient:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.model_name = OPENAI_MODEL_NAME
        self.temperature = float(OPENAI_TEMP)
        self.max_tokens = int(OPENAI_MAX_TOKENS)

    def complete(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[{"role": "user", "content": prompt}],
            temperature=self.temperature,
            max_tokens=self.max_tokens,
        )
        return response.choices[0].message.content.strip()
