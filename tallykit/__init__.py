"""Count words."""

import re

__all__ = ["count_words", "top_words"]


def count_words(text):
    """How many words `text` has."""
    return len(re.findall(r"[A-Za-z']+", text))


def top_words(text, n=3):
    """The `n` most common words, most common first."""
    counts = {}
    for word in re.findall(r"[A-Za-z']+", text.lower()):
        counts[word] = counts.get(word, 0) + 1
    return sorted(counts, key=lambda w: (-counts[w], w))[:n]
