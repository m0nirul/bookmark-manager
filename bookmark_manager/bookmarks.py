class Bookmark:
    def __init__(self, title, url):
        self.title = title
        self.url = url

    def __repr__(self):
        return f"Bookmark(title={self.title}, url={self.url})"

class BookmarkManager:
    def __init__(self):
        self.bookmarks = []

    def add_bookmark(self, bookmark):
        self.bookmarks.append(bookmark)

    def remove_bookmark(self, title):
        self.bookmarks = [b for b in self.bookmarks if b.title != title]

    def find_bookmark(self, title):
        for bookmark in self.bookmarks:
            if bookmark.title == title:
                return bookmark
        return None

    def __repr__(self):
        return f"BookmarkManager(bookmarks={self.bookmarks})"