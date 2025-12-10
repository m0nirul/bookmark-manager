from typing import List

from bookmark_manager.bookmark import Bookmark
from bookmark_manager.search import search_bookmarks

class BookmarkManager:
    def __init__(self):
        self.bookmarks: List[Bookmark] = []

    def add_bookmark(self, bookmark: Bookmark):
        self.bookmarks.append(bookmark)

    def edit_bookmark(self, index: int, bookmark: Bookmark):
        if 0 <= index < len(self.bookmarks):
            self.bookmarks[index] = bookmark

    def delete_bookmark(self, index: int):
        if 0 <= index < len(self.bookmarks):
            del self.bookmarks[index]

    def get_bookmarks(self) -> List[Bookmark]:
        return self.bookmarks

    def find_bookmarks(self, query: str) -> List[Bookmark]:
        return search_bookmarks(query, self.bookmarks)
