"""Count words."""

import re
import tomllib

__all__ = ["count_words", "load_settings", "most_common", "unique_words"]


def count_words(text):
    """How many words `text` has."""
    return len(re.findall(r"[A-Za-z']+", text))


def most_common(text, n=3):
    """The `n` most common words, most common first."""
    counts = {}
    for word in re.findall(r"[A-Za-z']+", text.lower()):
        counts[word] = counts.get(word, 0) + 1
    return sorted(counts, key=lambda w: (-counts[w], w))[:n]


def unique_words(text):
    """The distinct words in `text`, lower-cased, in order of first appearance. `None` has none."""
    text = text or ""
    seen = {}
    for word in re.findall(r"[A-Za-z']+", text.lower()):
        seen.setdefault(word, None)
    return list(seen)

def load_settings(path="tallykit.toml"):
    """Read `min_length` and `stop_words` from a TOML file; a missing file means the defaults."""
    settings = {"min_length": 1, "stop_words": []}
    try:
        with open(path, "rb") as handle:
            settings.update(tomllib.load(handle))
    except FileNotFoundError:
        pass
    return settings