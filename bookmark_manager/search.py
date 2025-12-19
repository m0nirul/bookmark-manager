import re
from bookmark_manager.bookmark import Bookmark


class Search:
    def __init__(self, bookmarks):
        self.bookmarks = bookmarks

    def search_by_title(self, query):
        """Search bookmarks by title using a case-insensitive regex search."""
        pattern = re.compile(re.escape(query), re.IGNORECASE)
        return [bookmark for bookmark in self.bookmarks if pattern.search(bookmark.title)]

    def search_by_url(self, query):
        """Search bookmarks by URL using a case-insensitive regex search."""
        pattern = re.compile(re.escape(query), re.IGNORECASE)
        return [bookmark for bookmark in self.bookmarks if pattern.search(bookmark.url)]

    def filter_by_tag(self, tag):
        """Filter bookmarks by tag."""
        return [bookmark for bookmark in self.bookmarks if tag in bookmark.tags]
