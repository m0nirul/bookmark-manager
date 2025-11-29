from bookmark_manager.bookmarks import BookmarkManager, Bookmark

if __name__ == "__main__":
    manager = BookmarkManager()
    manager.add_bookmark(Bookmark("Example", "http://example.com"))
    print(manager)