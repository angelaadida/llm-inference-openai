import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.responses.create(
    model="gpt-5-nano",
    input="Hãy giải thích AI là gì bằng tiếng Việt trong 3 câu"
)

print(response.output_text)