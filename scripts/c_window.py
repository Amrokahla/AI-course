# Part C: the context window, read from the model catalogue, and what filling it would cost first.

from assistant.core.client import Gemini
from assistant.core.settings import settings
from assistant.memory.context import ContextBudget
from assistant.trace.runs import Runs

limits = {m.name: m.input_token_limit for m in Gemini().client.models.list()}
window = limits["models/" + settings.chat_model]

prompts = ContextBudget(Runs().load("bad_run")).prompts
peak = max(prompts)
print("context window:", f"{window:,}", "tokens")
print("largest prompt this run sent:", peak, f"({peak / window * 100:.3f}% of the window)")

per_step = prompts[-1] - prompts[-2]
steps = window // per_step
spent = per_step * steps * (steps + 1) // 2
print("steps to fill the window:", f"{steps:,}")
print("prompt tokens to get there:", f"{spent:,}", f"(${spent / 1e6 * 0.30:,.0f} at $0.30 per million)")
