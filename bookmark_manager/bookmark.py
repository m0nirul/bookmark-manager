class Bookmark:
    def __init__(self, title: str, url: str):
        self.title = title
        self.url = url

    def __repr__(self):
        return f"Bookmark(title='{self.title}', url='{self.url}')"