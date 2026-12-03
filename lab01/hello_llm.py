import os
from dotenv import load_dotenv
import litellm

load_dotenv()

model = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-20b")

response = litellm.completion(
    model=model,
    messages=[
        {"role": "system", "content": "You are a concise, helpful AI assistant."},
        {"role": "user", "content": "In two sentences, explain what makes an AI system an agent."}
    ],
    temperature=0.3,
)

print("Model:", model)
print("Reply:", response.choices[0].message.content)
