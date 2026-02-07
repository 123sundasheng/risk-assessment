import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class DeepSeekClient:
    def __init__(self):
        self.api_key = os.getenv("DEEPSEEK_API_KEY")
        if not self.api_key:
            raise ValueError("DEEPSEEK_API_KEY not found in environment variables.")
        
        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://api.deepseek.com"
        )

    def get_completion(self, system_prompt: str, user_prompt: str, model="deepseek-chat", temperature=0.7):
        """
        Get completion from DeepSeek API.
        """
        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=temperature,
                stream=False
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"Error calling DeepSeek API: {e}")
            return None

if __name__ == "__main__":
    # Test client
    try:
        ds = DeepSeekClient()
        print("Testing DeepSeek API connection...")
        res = ds.get_completion("You are a helpful assistant.", "Hello, confirm you are working.")
        print(f"Response: {res}")
    except Exception as e:
        print(f"Setup Error: {e}")
