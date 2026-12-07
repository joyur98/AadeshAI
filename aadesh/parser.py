"""Turns a sentence into a small command dict.

Right now its just regex rules. Later we want an LLM fallback for the
sentences the rules cant understand (see parse_with_llm).
"""
import re
from typing import Optional

Command = dict

RULES = [
    (r"^(?:open|launch|start)\s+(?P<app>.+)$", "open_app"),
    (r"^(?:search|google)(?:\s+for)?\s+(?P<query>.+)$", "web_search"),
    (r"^type\s+(?P<text>.+)$", "type_text"),
    (r"^(?:take a )?screenshot$", "screenshot"),
    (r"^volume up$", "volume_up"),
    (r"^volume down$", "volume_down"),
    (r"^mute$", "mute"),
    (r"^lock(?: the)?(?: screen| laptop| pc)?$", "lock"),
    (r"^(?:shutdown|shut down)(?: the)?(?: laptop| pc)?$", "shutdown"),
    (r"^restart(?: the)?(?: laptop| pc)?$", "restart"),
]


def parse(text: str) -> Optional[Command]:
    text = text.lower().strip()
    for pattern, name in RULES:
        m = re.match(pattern, text)
        if m:
            return {"name": name, "args": m.groupdict()}
    return None


def parse_with_llm(text: str) -> Optional[Command]:
    # TODO: send the text to an LLM and ask for the same dict format back
    return None
