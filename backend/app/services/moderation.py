import random
import re
from dataclasses import dataclass

# Starter wordlist for Stage 1 pre-publish profanity & hate-speech filtering.
# Expandable in JSON/DB during Phase 3.
BLOCKED_TERMS = {
    "fuck",
    "shit",
    "bitch",
    "asshole",
    "bastard",
    "slut",
    "whore",
    "kys",
    "kill yourself",
    "rape",
    "terrorist",
}

_ADJECTIVES = [
    "Dhulikhel",
    "Kavre",
    "Himalayan",
    "Pine",
    "Midnight",
    "Silent",
    "Misty",
    "Cedar",
    "Alpine",
    "Crimson",
]

_ANIMALS = [
    "Owl",
    "Fox",
    "Hawk",
    "Panda",
    "Sparrow",
    "Lynx",
    "Falcon",
    "Deer",
    "Wolf",
    "Crane",
]


@dataclass
class ModerationResult:
    allowed: bool
    flagged_terms: list[str]
    reason: str | None = None


def check_confession_content(text: str) -> ModerationResult:
    """
    Stage 1 moderation: check submission for profanity or hate speech
    using normalized token matching and regex boundaries.
    """
    normalized = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    normalized = re.sub(r"\s+", " ", normalized).strip()

    found: list[str] = []
    for term in BLOCKED_TERMS:
        pattern = rf"\b{re.escape(term)}\b"
        if re.search(pattern, normalized):
            found.append(term)

    if found:
        return ModerationResult(
            allowed=False,
            flagged_terms=found,
            reason="Submission rejected by automated content filter due to prohibited language.",
        )

    return ModerationResult(allowed=True, flagged_terms=[])


def generate_anonymous_identity() -> tuple[str, str]:
    """Generate a random campus alias (e.g., DhulikhelOwl#402) and avatar ID."""
    handle = f"{random.choice(_ADJECTIVES)}{random.choice(_ANIMALS)}#{random.randint(100, 999)}"
    avatar_id = f"avatar_{random.randint(1, 12):02d}"
    return handle, avatar_id
