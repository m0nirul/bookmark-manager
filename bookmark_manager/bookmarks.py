from typing import List, Dict

class BookmarkManager:
    def __init__(self):
        self.bookmarks: List[Dict[str, str]] = []

    def add_bookmark(self, title: str, url: str) -> None:
        bookmark = {
            'title': title,
            'url': url
        }
        self.bookmarks.append(bookmark)

    def get_bookmarks(self) -> List[Dict[str, str]]:
        return self.bookmarks