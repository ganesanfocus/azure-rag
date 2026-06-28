from openai import AzureOpenAI

from app.config import Config
from app.prompts import SYSTEM_PROMPT, build_user_prompt


class AzureOpenAIService:

    def __init__(self):

        self.client = AzureOpenAI(
            api_key=Config.OPENAI_KEY,
            azure_endpoint=Config.OPENAI_ENDPOINT,
            api_version=Config.OPENAI_API_VERSION
        )

    def generate_answer(self, question: str, documents: list):

        context = "\n\n".join(
            doc["chunk"]
            for doc in documents
        )

        response = self.client.chat.completions.create(

            model=Config.OPENAI_DEPLOYMENT,

            temperature=0,

            max_completion_tokens=800,

            messages=[

                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },

                {
                    "role": "user",
                    "content": build_user_prompt(question, context)
                }

            ]

        )

        return response.choices[0].message.content