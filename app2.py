# https://learn.microsoft.com/ja-jp/azure/foundry/agents/quickstarts/prompt-agent?tabs=python#create-a-prompt-agent
# プロンプトエージェントを作成する。
# definition=PromptAgentDefinition(...) という部分がプロンプトエージェントの定義。

# 作成したエージェントはFoundryのエージェント一覧画面にも表示される（エージェントが残る）
# 存在しないエージェントを作成した場合は v1, 設定（モデル等）を変更すると v2, といったようにバージョンが作成される

# https://zenn.dev/microsoft/articles/99c7e4695fd22b

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

import os
from dotenv import load_dotenv
load_dotenv()


from azure.ai.projects.models import PromptAgentDefinition

PROJECT_ENDPOINT = os.getenv("PROJECT_ENDPOINT")
AGENT_NAME = os.getenv("AGENT_NAME")

# Create project client to call Foundry API
project = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential(),
)

# Create an agent with a model and instructions
agent = project.agents.create_version(
    agent_name=AGENT_NAME,
    definition=PromptAgentDefinition(
        model="gpt-4.1",  # supports all Foundry direct models"
        instructions="You are a helpful assistant that answers general questions",
    ),
)
print(f"Agent created (id: {agent.id}, name: {agent.name}, version: {agent.version})")