import unittest
from bookmark_manager.search import Search
from bookmark_manager.bookmark import Bookmark


class TestSearch(unittest.TestCase):
    def setUp(self):
        self.bookmarks = [
            Bookmark("Google", "https://www.google.com", ["search"]),
            Bookmark("GitHub", "https://www.github.com", ["code", "repository"]),
            Bookmark("Stack Overflow", "https://www.stackoverflow.com", ["qa", "programming"])
        ]
        self.search = Search(self.bookmarks)

    def test_search_by_title(self):
        results = self.search.search_by_title("google")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Google")

    def test_search_by_url(self):
        results = self.search.search_by_url("github")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].url, "https://www.github.com")

    def test_filter_by_tag(self):
        results = self.search.filter_by_tag("programming")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Stack Overflow")

if __name__ == '__main__':
    unittest.main()