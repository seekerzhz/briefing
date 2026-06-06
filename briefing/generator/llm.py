from __future__ import annotations

from dataclasses import dataclass

from briefing.config import Settings


@dataclass(frozen=True)
class LlmRequest:
    system_prompt: str
    user_prompt: str


class LlmClient:
    def complete(self, request: LlmRequest) -> str:
        raise NotImplementedError


class MockLlmClient(LlmClient):
    """Deterministic development client used until a real provider is configured."""

    def complete(self, request: LlmRequest) -> str:
        return ""


def build_llm_client(settings: Settings) -> LlmClient:
    if settings.llm.provider == "mock":
        return MockLlmClient()
    raise ValueError(f"Unsupported LLM provider: {settings.llm.provider}")

