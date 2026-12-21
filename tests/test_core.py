import unittest

import tallykit


class CoreTest(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(tallykit.count_words("a b c"), 3)

    def test_top_words(self):
        self.assertEqual(tallykit.top_words("b a b", 1), ["b"])


if __name__ == "__main__":
    unittest.main()
