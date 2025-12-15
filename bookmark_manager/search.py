from typing import List

from bookmark_manager.bookmark import Bookmark


class Search:
    def __init__(self, bookmarks: List[Bookmark]):
        self.bookmarks = bookmarks

    def search_by_title(self, title: str) -> List[Bookmark]:
        return [bookmark for bookmark in self.bookmarks if title.lower() in bookmark.title.lower()]

    def search_by_url(self, url: str) -> List[Bookmark]:
        return [bookmark for bookmark in self.bookmarks if url in bookmark.url]

    def search_by_tags(self, tags: List[str]) -> List[Bookmark]:
        return [bookmark for bookmark in self.bookmarks if any(tag in bookmark.tags for tag in tags)]