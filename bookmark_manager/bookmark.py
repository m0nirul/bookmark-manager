from dataclasses import dataclass, field
from typing import Optional
from urllib.parse import urlparse


@dataclass
class Bookmark:
    title: str
    url: str
    notes: Optional[str] = field(default='')
    tags: Optional[list[str]] = field(default_factory=list)
    
    def __post_init__(self):
        self.validate_url()
        self.validate_title()
        self.validate_tags()
    
    def validate_url(self):
        if not urlparse(self.url).scheme:
            raise ValueError('Invalid URL')
    
    def validate_title(self):
        if not self.title:
            raise ValueError('Title cannot be empty')
    
    def validate_tags(self):
        if not all(isinstance(tag, str) for tag in self.tags):
            raise ValueError('All tags must be strings')