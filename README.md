# Bookmark Manager

A simple command-line tool for managing bookmarks, helping users organize and retrieve web bookmarks efficiently.

## Installation

Create a virtual environment and install dependencies:

	python -m venv venv
	venv\Scripts\activate
	pip install -r requirements.txt

## Usage

Add a bookmark:

	python main.py add "Bookmark Name" "http://example.com"

Edit a bookmark:

	python main.py edit 1 "New Bookmark Name" "http://new-example.com"

Delete a bookmark:

	python main.py delete 1

Search bookmarks:

	python main.py search "keyword"

Export bookmarks:

	python main.py export bookmarks.txt