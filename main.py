import click
import json
import os

BOOKMARKS_FILE = 'bookmarks.json'

def load_bookmarks():
	if os.path.exists(BOOKMARKS_FILE):
		with open(BOOKMARKS_FILE, 'r') as f:
			return json.load(f)
	return []

def save_bookmarks(bookmarks):
	with open(BOOKMARKS_FILE, 'w') as f:
		json.dump(bookmarks, f, indent=4)

@click.group()
def cli():
	pass

@cli.command()
@click.argument('name')
@click.argument('url')
def add(name, url):
	bookmarks = load_bookmarks()
	bookmarks.append({'name': name, 'url': url})
	save_bookmarks(bookmarks)
	click.echo(f'Bookmark added: {name} ({url})')

@cli.command()
@click.argument('index', type=int)
@click.argument('name')
@click.argument('url')
def edit(index, name, url):
	bookmarks = load_bookmarks()
	if 0 <= index < len(bookmarks):
		bookmarks[index] = {'name': name, 'url': url}
	save_bookmarks(bookmarks)
	click.echo(f'Bookmark edited: {name} ({url})')
	else:
		click.echo('Invalid index')

@cli.command()
@click.argument('index', type=int)
def delete(index):
	bookmarks = load_bookmarks()
	if 0 <= index < len(bookmarks):
		del bookmarks[index]
	save_bookmarks(bookmarks)
	click.echo('Bookmark deleted')
	else:
		click.echo('Invalid index')

@cli.command()
@click.argument('keyword')
def search(keyword):
	bookmarks = load_bookmarks()
	results = [bm for bm in bookmarks if keyword.lower() in bm['name'].lower() or keyword.lower() in bm['url'].lower()]
	for result in results:
		click.echo(f'{result['name']}: {result['url']}')

@cli.command()
@click.argument('filename')
def export(filename):
	bookmarks = load_bookmarks()
	with open(filename, 'w') as f:
		for bm in bookmarks:
			f.write(f'{bm['name']}, {bm['url']}\n')
	click.echo(f'Bookmarks exported to {filename}')

if __name__ == '__main__':
	cli()