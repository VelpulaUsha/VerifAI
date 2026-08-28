import json
from openai import OpenAI
from config import HF_API_KEY

_client = None


def get_client():
    global _client
    if _client is None:
        if not HF_API_KEY:
            raise RuntimeError(
                "HUGGINGFACE_API_KEY is not set. Add it to your .env file."
            )
        _client = OpenAI(
            base_url="https://router.huggingface.co/v1",
            api_key=HF_API_KEY,
        )
    return _client


async def analyze_text_with_mistral(prompt):
    try:

        client = get_client()

        response = client.chat.completions.create(
            model="meta-llama/Llama-3.1-8B-Instruct",
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional fact-checking assistant. Always respond ONLY with valid JSON."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.1,
            max_tokens=400
        )

        generated_text = response.choices[0].message.content

        print("\nGenerated Text:\n")
        print(generated_text)

        start = generated_text.find("{")
        end = generated_text.rfind("}") + 1

        json_text = generated_text[start:end]

        analysis = json.loads(json_text)

        return analysis

    except Exception as e:

        print("\n===== HUGGING FACE ERROR =====")
        print(e)

        return {
            "assessment": "error",
            "reliability_score": 0,
            "reasoning": str(e)
        }