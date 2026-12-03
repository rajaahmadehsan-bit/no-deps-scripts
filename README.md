# no-deps-scripts

Three small command-line tools in one project, built with **only the Python standard library** (Python 3.10+). There is nothing to install.

| Command    | What it does                                              |
|------------|-----------------------------------------------------------|
| `organize` | Sorts files in a folder into sub-folders by file type     |
| `csv`      | Prints per-column stats for a CSV (type, missing, min/max, mean, median, top values) |
| `todo`     | A JSON-backed todo list with priorities                   |

## Usage

```sh
# File organizer: dry run first, then apply
python main.py organize ~/Downloads
python main.py organize ~/Downloads --apply

# CSV summary
python main.py csv sample_data/sales.csv
python main.py csv sample_data/sales.csv --json
python main.py csv data.csv --encoding cp1252   # default: UTF-8, then Latin-1

# Todo list (stored in ~/.todo.json, or set TODO_FILE / --file)
python main.py todo add Buy milk -p high
python main.py todo list
python main.py todo done 1
python main.py todo list --all
python main.py todo clear
```

Add `-v` before the command for verbose output, e.g. `python main.py -v organize . `.

## Layout

```
main.py          entry point (argparse sub-commands)
utils/           shared helpers: table/size formatting, filesystem, logging
organizer/       extension rules, move planning and the organize command
csvsummary/      CSV reading, column statistics and the csv command
todo/            Task model, JSON store and the todo command
tests/           unittest suite
sample_data/     example CSV
```

## Tests

```sh
python -m unittest discover -s tests -t .
```
