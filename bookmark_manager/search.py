from typing import List

from bookmark_manager.bookmark import Bookmark


def search_bookmarks(query: str, bookmarks: List[Bookmark]) -> List[Bookmark]:
    """Search bookmarks based on a query string."""
    return [bookmark for bookmark in bookmarks if query.lower() in bookmark.name.lower() or query.lower() in bookmark.url.lower()]
