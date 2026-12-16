import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

resp = client.chat.completions.create(model="openai/gpt-oss-120b", messages=[{"role": "user", "content": "explain polymorphism in one line"}], )

print(resp.choices[0].message.content)
