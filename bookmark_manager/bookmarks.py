from typing import List, Dict, Optional

from bookmark_manager.bookmark import Bookmark

class Bookmarks:
    def __init__(self):
        self._bookmarks: List[Bookmark] = []

    def add_bookmark(self, bookmark: Bookmark) -> None:
        if self._is_valid_bookmark(bookmark):
            self._bookmarks.append(bookmark)
        else:
            raise ValueError("Invalid bookmark")

    def _is_valid_bookmark(self, bookmark: Bookmark) -> bool:
        return bool(bookmark.name and bookmark.url)

    def get_all_bookmarks(self) -> List[Bookmark]:
        return self._bookmarks

    def search_bookmarks(self, query: str) -> List[Bookmark]:
        return [bookmark for bookmark in self._bookmarks if query.lower() in bookmark.name.lower() or query.lower() in bookmark.url.lower()]
