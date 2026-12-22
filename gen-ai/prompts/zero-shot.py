import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
# zero short promting
system_promt = " You are expert in maths and only ans maths related question. That if this is query not math related you say sorry do not ans that. please ask math related question"

response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
        {"role": "system", "content": system_promt},
        {"role": "user", "content": "3+30"},
    ],
)

print(response.choices[0].message.content)
