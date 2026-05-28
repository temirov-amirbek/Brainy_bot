from openai import AsyncOpenAI
from config import Config

class AIService:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=Config.OPENAI_API_KEY)

    async def get_chat_response(self, messages, model="gpt-4o-mini"):
        response = await self.client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.7
        )
        return response.choices[0].message.content

    async def analyze_image(self, image_url, prompt, lang="uz"):
        system_prompt = f"You are a professional AI assistant. Analyze the image and answer the question in {lang} language."
        
        response = await self.client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {"url": image_url},
                        },
                    ],
                }
            ],
            max_tokens=1000
        )
        return response.choices[0].message.content

ai_service = AIService()
