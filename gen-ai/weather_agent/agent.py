# chain of thought prompting
import json
import os
from typing import Optional

import requests
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)


def run_command(cmd: str):
    result = os.system(cmd)
    return result


def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url)

    if response.status_code == 200:
        return f"Then weather in {city} is {response.text}"
    return "something want wrong"


available_tools = {
    "get_weather": get_weather,
    "run_command": run_command
    }

# chain of thought prompting:
system_promt = """
  you are an expert AI Assistant in resolving user queries using chain of thought
  You work on START,PLAN and OUTPUT steps.
  You need to first PLAN what needs to be done. The PLAN can be multiple steps
  Once you think enough PLAN has been done, finally you can give an OUTPUT.
  you can also call a tool if required from the list of available tools
  for every tools call wait for then observe step which is then output from then called tools.
  
  Rules:
  - Strictly Follow then given JSON output format
  - Only run one step at a time.
  - The sequence of steps is START (where user gives an input), PLAN (That can be multiple times) and finally OUTPUT (which is going to then displayed to then user)
  
  Output JSON Format:
  {"step": "START" | "PLAN" | "OUTPUT" | "TOOL", "content": "string", "tool":"string", "input": "string"}
  
  Available Tools:
  - get_weather(city:str): takes city name as an input string and return then weather info about then city
  - run_command(cmd:str): takes a system linux command as string and executes the commond on users system and return then ouput from that commond 
  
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
  
    Example2 :
    START: what is the weather of Dhaka?
    PLAN: {"step":"PLAN", "content": "Seems like user is interested in gettting weather of Dhaka in Bangladesh"}
    PLAN: {"step":"PLAN", "content": "Lets see of we have any available tools from the list of available tools"}
    PLAN: {"step":"PLAN", "content": "Great, we have get_weather tool available for this query."}
    PLAN: {"step":"PLAN", "content": "I Need to call get_weather tool for Dhaka as input for city"}
    PLAN: {"step":"TOOL", "tool":"get_weather", "input": "Dhaka"}
    PLAN: {"step":"OBSERVE", "tool":"get_weather", "output": "Then temp of Dhaka is cloudy with 20 C"}
    PLAN: {"step":"PLAN", "content": "Great I got then weather info about Dhaka"}
    OUTPUT: {"step":"OUTPUT", "content": "The current weather in dhaka is 20 c with some cloudy sky"}
"""

message_history = [
    {"role": "system", "content": system_promt},
]


class WeatherAgentValidation(BaseModel):
    step: str = Field(..., description="the id of then Step")
    content: Optional[str] = Field(..., description="Then optional string content")
    tool: Optional[str] = Field(..., description="Then id of the tool to call")
    input: Optional[str] = Field(..., description="this input filed get value")

while True:
    
    user_query = input(" ")

    message_history.append({"role": "user", "content": user_query})

    while True:
        response = client.chat.completions.parse(
            model="gemini-3.5-flash-lite",
            response_format=WeatherAgentValidation,
            messages=message_history,
        )

        raw = response.choices[0].message.content

        message_history.append({"role": "assistant", "content": raw})

        parsed = response.choices[0].message.parsed

        if parsed.step == "START":
            print("Starting..", parsed.content)
            message_history.append({"role": "user", "content": raw})
            continue

        if parsed.step == "TOOL":
            tool_to_call = parsed.tool
            tool_input = parsed.input
            print(f"Tool..: {tool_to_call} ({tool_input})")

            tool_response = available_tools[tool_to_call](tool_input)
            message_history.append(
                {
                    "role": "user",
                    "content": json.dumps(
                        {
                            "step": "OBSERVE",
                            "tools": tool_to_call,
                            "input": tool_input,
                            "output": tool_response,
                        }
                    ),
                }
            )
            continue

        if parsed.step == "PLAN":
            print("Planing...", parsed.content)
            message_history.append({"role": "user", "content": raw})
            continue

        if parsed.step == "OUTPUT":
            print("Output..", parsed.content)
            break
