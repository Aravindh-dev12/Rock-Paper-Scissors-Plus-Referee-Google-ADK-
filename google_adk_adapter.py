from typing import List, Callable, Optional
def create_adk_agent(
    name: str,
    instruction: str,
    tools_list: Optional[List[Callable]] = None,
    model: Optional[str] = None,
    description: Optional[str] = None,
):
    try:
        from google.adk.agents.llm_agent import Agent
    except Exception:
        try:
            from google.adk.agents import Agent
        except Exception:
            raise ImportError("google-adk package not found or import path differs. Install google-adk or adjust imports.")
    agent = Agent(
        model=model,
        name=name,
        description=description or name,
        instruction=instruction,
        tools=tools_list or [],
    )
    return agent
