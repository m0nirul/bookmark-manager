class Bookmark:
    def __init__(self, title, url, notes='', tags=None):
        self.title = title
        self.url = url
        self.notes = notes
        self.tags = tags if tags is not None else []

    def __repr__(self):
        return f"Bookmark(title='{self.title}', url='{self.url}')"