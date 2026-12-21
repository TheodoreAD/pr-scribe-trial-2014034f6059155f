import unittest

import tallykit


class CoreTest(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(tallykit.count_words("a b c"), 3)

    def test_most_common(self):
        self.assertEqual(tallykit.most_common("b a b", 1), ["b"])
    def test_unique_words(self):
        self.assertEqual(tallykit.unique_words("B a b A"), ["b", "a"])
    def test_unique_words_of_none_is_empty(self):
        self.assertEqual(tallykit.unique_words(None), [])
    def test_load_settings_defaults(self):
        self.assertEqual(tallykit.load_settings("missing.toml"), {"min_length": 1, "stop_words": []})


if __name__ == "__main__":
    unittest.main()
