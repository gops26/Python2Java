from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()



client = OpenAI()

def chat(message):
    resp = client.responses.create(
        model="gpt-4.1-nano",
        tools=[
            {
                "type": "mcp",
                "server_label": "tavily_search",
                "server_url": "https://mcp.tavily.com/mcp/?tavilyApiKey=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",
                "require_approval": "never",  # or "always" to confirm each tool   call
            }

        ],
        input=message
    )
    return resp.output_text


while True:
    input_llm = input()

    if input_llm == "1":
        break
    print(chat(input_llm))