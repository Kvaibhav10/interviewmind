import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
class AiClient:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("GROQ_API_KEY")  , base_url="https://api.groq.com/openai/v1")
        self.model = "openai/gpt-oss-20b"
    def ask(self, prompt):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "system", "content": "show me in hind englis and tamil "},
                      {"role": "user", "content": prompt},],
        )
        return response.choices[0].message.content

