"""
Unified LLM helper used across the course.

It prefers a real provider when an API key is present, otherwise it falls back
to a deterministic MockLLM so notebooks run end-to-end on any machine without
network access.

Public surface:
    chat(messages, *, model=None, temperature=0.0, max_tokens=512) -> str
    chat_with_tools(messages, tools, ...)                          -> dict
    get_provider()                                                 -> str
"""
from __future__ import annotations

import hashlib
import json
import os
import re
from typing import Any, Callable


def get_provider() -> str:
    """Return 'anthropic', 'openai', or 'mock' based on environment."""
    if os.getenv("ANTHROPIC_API_KEY"):
        try:
            import anthropic  # noqa: F401
            return "anthropic"
        except ImportError:
            pass
    if os.getenv("OPENAI_API_KEY"):
        try:
            import openai  # noqa: F401
            return "openai"
        except ImportError:
            pass
    return "mock"


# ---------------------------------------------------------------------------
# MockLLM: deterministic, plausible-looking responses with light templating.
# ---------------------------------------------------------------------------

def _mock_response(messages: list[dict], tools: list[dict] | None = None) -> dict:
    """Return a chat-like response derived from the last user message."""
    user = ""
    system = ""
    for m in messages:
        if m["role"] == "system":
            system = str(m["content"])
        elif m["role"] == "user":
            user = str(m["content"])

    text = user.lower()

    # If tools are advertised and the message looks like it needs one, call it.
    if tools:
        for t in tools:
            name = t["name"]
            # Crude keyword triggers
            triggers = {
                "calculator": ["calculate", "compute", "math", "+", "-", "*", "/", "sum", "product"],
                "search": ["search", "find", "look up", "what is", "who is"],
                "web_search": ["search", "find", "look up", "news"],
                "get_weather": ["weather", "temperature", "forecast"],
                "get_time": ["time", "date", "clock"],
                "retrieve": ["document", "policy", "manual", "according"],
            }
            keys = triggers.get(name, [name])
            if any(k in text for k in keys):
                # Try to extract a numerical expression for calculator
                if name == "calculator":
                    expr_match = re.search(r"[-+*/()\d\s.]{3,}", user)
                    args = {"expression": expr_match.group(0).strip() if expr_match else "2+2"}
                elif name in ("search", "web_search", "retrieve"):
                    args = {"query": user[:120]}
                elif name == "get_weather":
                    args = {"location": "San Francisco"}
                else:
                    args = {}
                return {
                    "stop_reason": "tool_use",
                    "tool_use": {"name": name, "input": args},
                    "text": f"I'll use the {name} tool.",
                }

    # Plain answer
    if "json" in (system + user).lower():
        # Try to emit a small JSON object for downstream parsing.
        seed = int(hashlib.md5(user.encode()).hexdigest(), 16) % 5
        body = {
            "score": (seed % 5) + 1,
            "rationale": "Mock rationale describing the assessment.",
            "passes": seed % 2 == 0,
        }
        return {"stop_reason": "end_turn", "text": json.dumps(body), "tool_use": None}

    # Default: echo a concise paraphrase.
    snippet = user.strip().splitlines()[0][:160] if user.strip() else "Hello!"
    return {
        "stop_reason": "end_turn",
        "text": f"[mock-llm] Acknowledged: {snippet}",
        "tool_use": None,
    }


# ---------------------------------------------------------------------------
# Real provider adapters.
# ---------------------------------------------------------------------------

def _anthropic_chat(messages: list[dict], tools: list[dict] | None, model: str | None,
                    temperature: float, max_tokens: int) -> dict:
    import anthropic
    client = anthropic.Anthropic()
    sys_msgs = [m["content"] for m in messages if m["role"] == "system"]
    chat_msgs = [m for m in messages if m["role"] != "system"]
    kwargs: dict[str, Any] = dict(
        model=model or "claude-sonnet-4-20250514",
        max_tokens=max_tokens,
        temperature=temperature,
        messages=chat_msgs,
    )
    if sys_msgs:
        kwargs["system"] = "\n\n".join(sys_msgs)
    if tools:
        kwargs["tools"] = [
            {
                "name": t["name"],
                "description": t.get("description", ""),
                "input_schema": t.get("parameters") or t.get("input_schema") or {"type": "object", "properties": {}},
            }
            for t in tools
        ]
    resp = client.messages.create(**kwargs)
    text_parts: list[str] = []
    tool_use: dict | None = None
    for block in resp.content:
        if block.type == "text":
            text_parts.append(block.text)
        elif block.type == "tool_use":
            tool_use = {"name": block.name, "input": block.input}
    return {
        "stop_reason": resp.stop_reason,
        "text": "".join(text_parts),
        "tool_use": tool_use,
    }


def _openai_chat(messages: list[dict], tools: list[dict] | None, model: str | None,
                 temperature: float, max_tokens: int) -> dict:
    from openai import OpenAI
    client = OpenAI()
    kwargs: dict[str, Any] = dict(
        model=model or "gpt-4o-mini",
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    if tools:
        kwargs["tools"] = [
            {
                "type": "function",
                "function": {
                    "name": t["name"],
                    "description": t.get("description", ""),
                    "parameters": t.get("parameters") or {"type": "object", "properties": {}},
                },
            }
            for t in tools
        ]
    resp = client.chat.completions.create(**kwargs)
    choice = resp.choices[0]
    msg = choice.message
    tool_use = None
    if msg.tool_calls:
        tc = msg.tool_calls[0]
        try:
            args = json.loads(tc.function.arguments)
        except json.JSONDecodeError:
            args = {"_raw": tc.function.arguments}
        tool_use = {"name": tc.function.name, "input": args}
    return {
        "stop_reason": choice.finish_reason,
        "text": msg.content or "",
        "tool_use": tool_use,
    }


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def chat(messages: list[dict], *, model: str | None = None,
         temperature: float = 0.0, max_tokens: int = 512) -> str:
    """Send messages, return assistant text."""
    return chat_with_tools(messages, tools=None, model=model,
                           temperature=temperature, max_tokens=max_tokens)["text"]


def chat_with_tools(messages: list[dict], tools: list[dict] | None = None, *,
                    model: str | None = None, temperature: float = 0.0,
                    max_tokens: int = 512) -> dict:
    """Return a dict with keys: text, stop_reason, tool_use (or None)."""
    provider = get_provider()
    if provider == "anthropic":
        return _anthropic_chat(messages, tools, model, temperature, max_tokens)
    if provider == "openai":
        return _openai_chat(messages, tools, model, temperature, max_tokens)
    return _mock_response(messages, tools)


def run_tool(tool_fn: Callable, tool_input: dict) -> Any:
    """Execute a tool function with kwargs from tool_input."""
    return tool_fn(**tool_input)
