# How words are counted

A word is a run of ASCII letters and apostrophes. Digits and hyphens end a word, so `state-of-the-art` is four words and `v2` is one. Case is folded only by `unique_words` and `most_common`; `count_words` does not care.

These rules are deliberately small. A caller that needs Unicode word boundaries should use a segmentation library instead.
