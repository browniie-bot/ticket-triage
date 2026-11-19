"""Label incoming support tickets with Claude."""

import anthropic

from triage.labels import LABELS, parse_label

MODEL = "claude-haiku-4-5-20251001"


class Triage:
    """Give each support ticket one label."""

    def __init__(self, api_key: str, model: str = MODEL) -> None:
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = model

    def label(self, ticket: str) -> str:
        """Ask the model for one label and read it from the answer."""
        reply = self.client.messages.create(
            model=self.model,
            max_tokens=20,
            temperature=1.0,
            system=f"Answer with one of these labels only: {', '.join(LABELS)}.",
            messages=[{"role": "user", "content": ticket}],
        )
        return parse_label("".join(block.text for block in reply.content if block.type == "text"))
