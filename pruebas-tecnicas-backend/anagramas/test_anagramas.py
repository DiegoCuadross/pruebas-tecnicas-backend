import unittest
from anagramas import group_anagrams


class TestAnagramas(unittest.TestCase):

    def test_example(self):
        result = group_anagrams(
            ["eat", "tea", "tan", "ate", "nat", "bat"]
        )

        self.assertEqual(len(result), 3)

    def test_empty(self):
        self.assertEqual(group_anagrams([]), [])


if __name__ == "__main__":
    unittest.main()