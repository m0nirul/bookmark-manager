from .validators import is_valid_url, is_valid_title

class Bookmark:
    def __init__(self, title: str, url: str):
        if not is_valid_title(title):
            raise ValueError("Title is invalid")
        if not is_valid_url(url):
            raise ValueError("URL is invalid")
        self.title = title
        self.url = url

    def __repr__(self):
        return f"Bookmark(title={self.title}, url={self.url})"