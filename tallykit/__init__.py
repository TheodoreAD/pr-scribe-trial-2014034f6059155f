"""Count words."""

import re

__all__ = ["count_words", "most_common", "unique_words"]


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