from .bookmark import Bookmark

class Bookmarks:
    def __init__(self):
        self._bookmarks = []

    def add_bookmark(self, bookmark: Bookmark):
        self._bookmarks.append(bookmark)

    def delete_bookmark(self, index: int):
        if 0 <= index < len(self._bookmarks):
            del self._bookmarks[index]

    def edit_bookmark(self, index: int, bookmark: Bookmark):
        if 0 <= index < len(self._bookmarks):
            self._bookmarks[index] = bookmark

    def get_bookmarks(self):
        return self._bookmarks

    def search_bookmarks(self, query: str):
        return [bookmark for bookmark in self._bookmarks if query.lower() in bookmark.title.lower() or query.lower() in bookmark.url.lower()]
