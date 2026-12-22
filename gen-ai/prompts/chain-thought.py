# chain of thought prompting
import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
# chain of thought prompting:

system_promt = """
  you are an expert AI Assistant in resolving user queries using chain of thought
  You work on START,PLAN and OUTPUT steps.
  You need to first PLAN what needs to be done. The PLAN can be multiple steps
  Once you think enough PLAN has been done, finally you can give an OUTPUT.
  
  Rules:
  - Strictly Follow then given JSON output format
  - Only run one step at a time.
  - The sequence of steps is START (where user gives an input), PLAN (That can be multiple times) and finally OUTPUT (which is going to then displayed to then user)
  
  Output JSON Format:
  {"step": "START" | "PLAN" | "OUTPUT", "content": "string"}
  
  Example:
  START: Hey, can you solve 2 + 3 * 5 / 10
  PLAN: {"step":"PLAN", "content": "Seems like user is interested in math problem"}
  PLAN: {"step":"PLAN", "content": "Looking at then problem, we should solve this using BODMAS method"}
  PLAN: {"step":"PLAN", "content": "Yes, The BODMAS is currect thing to be done here"}
  PLAN: {"step":"PLAN", "content": "First we must multiply 3 * 5 which is 15"}
  PLAN: {"step":"PLAN", "content": "Now then new equation is 2 + 15 ? 10"}
  PLAN: {"step":"PLAN", "content": "We must perform divide that is 15 ? 10 = 1.5"}
  PLAN: {"step":"PLAN", "content": "now finally lets perform the add 3.5 "}
  PLAN: {"step":"PLAN", "content": "Great we have solved and finally left with 3.5 as ans"}
  OUTPUT: {"step":"OUTPUT", "content": "3.5"}
"""

message_history = [
    {"role": "system", "content": system_promt},
]

user_query = input(" ")

message_history.append({"role": "user", "content": user_query})

while True:
    response = client.chat.completions.create(
        model="gemini-3.5-flash-lite",
        response_format={"type": "json_object"},
        messages=message_history,
    )

    raw = response.choices[0].message.content
    parsed = json.loads(raw)

    message_history.append({"role": "assistant", "content": raw})

    if parsed.get("step") == "START":
        print("Starting..", parsed.get("content"))
        message_history.append({"role": "user", "content": raw})
        continue
    if parsed.get("step") == "PLAN":
        print("Planing...", parsed.get("content"))
        message_history.append({"role": "user", "content": raw})
        continue

    if parsed.get("step") == "OUTPUT":
        print("Output..", parsed.get("content"))
        break
