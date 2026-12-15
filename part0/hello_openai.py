from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

response = client.responses.create(
    model="gpt-6-luna",
    input="In one sentence, what is an e-commerce checkout?",
)

print(response.output_text)
print(response.usage)