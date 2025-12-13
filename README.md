# Bookmark Manager

A simple command-line tool for managing bookmarks.

## Features
- Add, edit, and delete bookmarks
- Search and filter bookmarks
- Export bookmarks to a file

## Installation

```bash
pip install .
```

## Usage

### Adding a Bookmark

```bash
bookmark-manager add --url https://example.com --title 'Example Website'
```

### Editing a Bookmark

```bash
bookmark-manager edit --id 1 --title 'New Title'
```

### Deleting a Bookmark

```bash
bookmark-manager delete --id 1
```

### Searching Bookmarks

```bash
bookmark-manager search --query 'example'
```

### Exporting Bookmarks

```bash
bookmark-manager export --file bookmarks.json
```