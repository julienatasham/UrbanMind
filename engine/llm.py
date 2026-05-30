
import os
from openai import OpenAI


class LLM:
    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("gsk_T8rQrtidnXqZO5HJHlJcWGdyb3FYZkhwe8oKfWUn3cCPOYWDNv"),
            base_url="https://api.groq.com/openai/v1"
        )

    def respond(self, messages):
        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            temperature=0.7
        )
        return response.choices[0].message.content