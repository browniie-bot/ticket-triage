"""The labels a support ticket can get, and how to read one from a model's answer."""

LABELS = ("billing", "bug", "account", "feature request", "other")


def parse_label(answer: str) -> str:
    """Return the first known label named in an answer, or `other`."""
    lowered = answer.lower()
    for label in LABELS:
        if label in lowered:
            return label
    return "other"
