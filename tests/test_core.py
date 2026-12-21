import unittest

import tallykit


class CoreTest(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(tallykit.count_words("a b c"), 3)

    def test_top_words(self):
        self.assertEqual(tallykit.top_words("b a b", 1), ["b"])
    def test_unique_words(self):
        self.assertEqual(tallykit.unique_words("B a b A"), ["b", "a"])
    def test_unique_words_of_none_is_empty(self):
        self.assertEqual(tallykit.unique_words(None), [])


if __name__ == "__main__":
    unittest.main()
