import re
from typing import Iterable

BANNED = {
    # English
    "idiot", "stupid", "dumb", "moron", "fool", "loser",
    "jerk", "asshole", "bastard", "shit", "fuck", "fucking",
    "motherfucker", "retard", "trash", "scum",

    # Romanian
    "prost", "idiotule", "tampit", "bou", "dobitoc",
    "handicapat", "tigane", "dracu", "sictir",
    "javra", "gunoi", "porc", "fraier", "nesimtit",
}

LEET_MAP = str.maketrans({
    "@": "a", "4": "a",
    "3": "e",
    "1": "i", "!": "i", "|": "i",
    "0": "o",
    "$": "s", "5": "s",
    "7": "t",
})

# (false positives)
ALLOWLIST = {
    "Scunthorpe", "assistant",  
}

def normalize(text: str) -> str:
    t = text.casefold().translate(LEET_MAP)
    t = re.sub(r"\s+", " ", t).strip()
    return t

def tokenize(text: str) -> Iterable[str]:
    return [w for w in re.split(r"[^a-zăâîșțA-Z0-9]+", text) if len(w) >= 2]

def is_offensive(user_text: str) -> bool:
    t = normalize(user_text)
    if any(a.lower() in t for a in ALLOWLIST):
        return False
    words = set(tokenize(t))
    return any(bad in words for bad in BANNED)