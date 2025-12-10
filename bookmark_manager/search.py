import re

from bookmark_manager.bookmark import Bookmark

class Search:
    def __init__(self, bookmarks: list[Bookmark]):
        self.bookmarks = bookmarks

    def search(self, query: str) -> list[Bookmark]:
        query = query.lower()
        results = []
        for bookmark in self.bookmarks:
            if query in bookmark.title.lower() or query in bookmark.url.lower():
                results.append(bookmark)
        return results

    def filter(self, tag: str) -> list[Bookmark]:
        tag = tag.lower()
        results = []
        for bookmark in self.bookmarks:
            if tag in [t.lower() for t in bookmark.tags]:
                results.append(bookmark)
        return results