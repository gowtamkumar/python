import os

import requests
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)


def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url)

    if response.status_code == 200:
        return f"Then weather in {city} is {response.text}"
    return "something want wrong"


def main():
    user_query = input("> ")
    response = client.chat.completions.create(
        model="gemini-3.5-flash-lite",
        messages=[
            {"role": "user", "content": user_query},
        ],
    )

    print(response.choices[0].message.content)


print(get_weather("goa"))

# https://wttr.in/{city}?format=%C+%t
