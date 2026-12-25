"""
Setup:
1. uv init --python 3.12 my-agent && cd my-agent && uv add 'use-me==1.0.12'
2. uv run use-me login   (or export USE_ME_API_KEY=bu_... from https://cloud.browser-use.com/new-api-key)

Runs on the default model (bu-4.0) in a Use Me Cloud browser. For a local browser and your own model:
    Agent(task, llm=ChatOpenAI('gpt-6-luna'), browser=Browser('chromium'))   # or Browser('chrome'): your open Chrome
"""

from use_me import Agent

agent = Agent('Find the number of stars of the following repos: use-me, playwright, stagehand, react, nextjs')
result = agent.run_sync()
print(result.final_result())
