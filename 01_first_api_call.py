import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

endpoint = "https://edw-dev-foundry.services.ai.azure.com/openai/v1"
deployment_name = "gpt-4.1-mini"
api_key = os.environ["OPENAI_KEY"]

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

response = client.responses.create(
    model=deployment_name,
    input="What is the capital of France?",
)

print(f"answer: {response.output[0]}")
