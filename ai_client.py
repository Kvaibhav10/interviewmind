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
            messages=[{"role": "system", "content": "You are a helpful assistant. Reply in English only. Follow the reply format exactly."},
                      {"role": "user", "content": prompt},],
        )
        return response.choices[0].message.content

