from bookmark_manager.bookmark import Bookmark

class Bookmarks:
    def __init__(self):
        self.bookmarks = []

    def add_bookmark(self, bookmark: Bookmark):
        self.bookmarks.append(bookmark)

    def edit_bookmark(self, index: int, new_bookmark: Bookmark):
        if 0 <= index < len(self.bookmarks):
            self.bookmarks[index] = new_bookmark

    def delete_bookmark(self, index: int):
        if 0 <= index < len(self.bookmarks):
            del self.bookmarks[index]

    def search_bookmarks(self, query: str) -> list:
        query_lower = query.lower()
        return [bookmark for bookmark in self.bookmarks if query_lower in bookmark.name.lower() or query_lower in bookmark.url.lower()]

    def export_bookmarks(self, file_path: str):
        with open(file_path, 'w') as file:
            for bookmark in self.bookmarks:
                file.write(f'{bookmark.name},{bookmark.url}\n')