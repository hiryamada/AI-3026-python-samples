# https://learn.microsoft.com/ja-jp/azure/foundry/quickstarts/get-started-code?tabs=python
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

import os
from dotenv import load_dotenv
load_dotenv()

PROJECT_ENDPOINT = os.getenv("PROJECT_ENDPOINT")
AGENT_NAME = os.getenv("AGENT_NAME")

# Create project and openai clients to call Foundry API
project = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()

# Run a responses API call
response = openai.responses.create(
    # conversationはここでは渡していない
    model="gpt-4.1",  # supports all Foundry direct models
    input="hello! answer in Japanese",
)
print(f"Response output: {response.output_text}")