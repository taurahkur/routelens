"""Hard caps from the Zindi challenge rules.

One generative model, at most 15 model calls and 12,000 generated tokens per
question -- counting thinking, retries and self-checks. Charge every call.
"""

MAX_CALLS = 15
MAX_TOKENS = 12_000


class BudgetExceeded(RuntimeError):
    """Raised when a question would exceed the published limits."""


class CallBudget:
    def __init__(self, max_calls: int = MAX_CALLS, max_tokens: int = MAX_TOKENS) -> None:
        self.max_calls = max_calls
        self.max_tokens = max_tokens
        self.calls = 0
        self.tokens = 0
        self.log: list[dict] = []

    def charge(self, generated_tokens: int, label: str = "") -> None:
        if generated_tokens < 0:
            raise ValueError("generated_tokens must be >= 0")
        if self.calls + 1 > self.max_calls:
            raise BudgetExceeded(f"call cap reached ({self.max_calls})")
        if self.tokens + generated_tokens > self.max_tokens:
            raise BudgetExceeded(f"token cap reached ({self.max_tokens})")
        self.calls += 1
        self.tokens += generated_tokens
        self.log.append({"n": self.calls, "tokens": generated_tokens, "label": label})

    def remaining(self) -> tuple[int, int]:
        return self.max_calls - self.calls, self.max_tokens - self.tokens
