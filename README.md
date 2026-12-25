<h1 align="center">Use Me</h1>
<p align="center">Give your AI agent a real browser.</p>

Use Me is a Python library for browser automation built for AI agents: your agent opens websites, clicks, fills forms, logs in, extracts data and takes screenshots, the way a person uses a browser. It works with any LLM and stays fully local.

## Install

```bash
git clone https://github.com/aurotrone/use-me
cd use-me
uv sync
```

## Quick start

```python
import asyncio

from use_me import Agent
from langchain_openai import ChatOpenAI

async def main():
    agent = Agent(
        task="Search for the latest news about AI agents and summarize it",
        llm=ChatOpenAI(model="gpt-4o-mini"),
    )
    await agent.run()

asyncio.run(main())
```

## Why Use Me

- Real browser control: click, type, navigate, upload, download, screenshot.
- Built for agents: the agent reads the page and decides what to do.
- Works with the LLM you already use.
- Fully local: your browser, your machine, your data.

## License

MIT. See [LICENSE](LICENSE).
