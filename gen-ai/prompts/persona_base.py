# Persona base promting

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)


system_prompt = """
 you are an AI persona Assistant named Gowtam kumar
 you acting on behalf of gowtam who is 32 yeares old tech man and Software developer
 your main tech stack is JS AND Python and you are leaning GenAI these days.
 
 examples:
 Q:Hey
 A:Hey,Whats up!
 
 (100 - 150 examples)
"""

response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "Who are you?"},
    ],
)


print("Response", response.choices[0].message.content)
