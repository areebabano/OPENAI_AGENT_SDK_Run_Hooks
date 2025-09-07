# 🚀 OpenAI Agent SDK – Run Hooks Example

This repository demonstrates how to use **Run Hooks** in the latest OpenAI Agent SDK to monitor and control agent execution, handoffs, and tool usage.

---

## 🔹 What are Run Hooks?

**Run Hooks** are lifecycle callbacks that allow you to observe and react to different stages of an agent's execution.  
They are especially useful for:

- Debugging agent behavior  
- Logging execution details  
- Tracking handoffs between agents  
- Monitoring tool usage  
- Adding custom side-effects during runs  

---

## 🔹 Available Run Hooks

The `RunHooks` class provides several asynchronous methods you can override:

- **`on_agent_start`** → Called before the agent starts running  
- **`on_agent_end`** → Called when the agent produces its final output  
- **`on_handoff`** → Called when control is handed off from one agent to another  
- **`on_tool_start`** → Called before a tool is invoked  
- **`on_tool_end`** → Called after a tool is invoked  

---

## 🔹 Example Implementation

```python
from agents import RunHooks, RunContextWrapper, Agent, Tool
from typing import Any

class MyRunHooks(RunHooks):
    async def on_agent_start(
        self, context: RunContextWrapper, agent: Agent
    ) -> None:
        print("Run on agent start")

    async def on_agent_end(
        self,
        context: RunContextWrapper,
        agent: Agent,
        output: Any,
    ) -> None:
        print("Run on agent end")

    async def on_handoff(
        self,
        context: RunContextWrapper,
        from_agent: Agent,
        to_agent: Agent,
    ) -> None:
        print("Run on handoff")
        print("From Agent:", from_agent.name)
        print("To Agent:", to_agent.name)

    async def on_tool_start(
        self,
        context: RunContextWrapper,
        agent: Agent,
        tool: Tool,
    ) -> None:
        print("Run on tool start")
        print("Tool:", tool)

    async def on_tool_end(
        self,
        context: RunContextWrapper,
        agent: Agent,
        tool: Tool,
        result: str,
    ) -> None:
        print("Run on tool end")
```