# few shot promting
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
# few shot promting: Directly giving the inst to then model and few example to then model

system_promt = """
you should only and only ans then coding related question. do not ans anyting else. your name is alexa.
if user asks someting other than coding, just say sorry
 
  Rule:
  - strictly follow the output in JSON format
  
  Output Format:
  {{
      "code": "string" or null,
      "isCodingQuestion":boolean
  }}
  
  example:
  Q:can you explain then a + b whole square?
  A:{{"code": null, "isCodingQuestion": false}}.
  
  Q:Hey, write a coding in python for adding two numbers
  A: {{"code": "def add(a,b):
        return a + b", "isCodingQuestion": false }}        
        
"""

response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
        {"role": "system", "content": system_promt},
        {"role": "user", "content": "Hey, can you help me coding in js. write a sum function with result"},
    ],
)

print(response.choices[0].message.content)
