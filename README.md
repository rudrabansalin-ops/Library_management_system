# Library Management System

A small command-line Library Management System implemented in Python. It supports adding and viewing books and members, issuing and returning books, and viewing issue records. The project reads and writes CSV files for persistence and includes robust parsing to tolerate some malformed CSV rows.

## Features

- Add Book, View All Books
- Issue Book, Return Book
- View All Issue Records
- Search Books by Title
- Filter Books by Genre
- View Overdue Books
- Add Member, View All Members

These features are exposed through the interactive menu in [main.py](C:/TYPE/projects/library_management_system/main.py).

## Project Structure

- [main.py](C:/TYPE/projects/library_management_system/main.py) — CLI entrypoint and menu loop
- [book.py](C:/TYPE/projects/library_management_system/book.py) — Book model and (de)serialization helpers
- [member.py](C:/TYPE/projects/library_management_system/member.py) — Member model and helpers
- [issue_record.py](C:/TYPE/projects/library_management_system/issue_record.py) — Issue record model
- [library_manager.py](C:/TYPE/projects/library_management_system/library_manager.py) — Managers for books, members, and issues
- [file_handler.py](C:/TYPE/projects/library_management_system/file_handler.py) — CSV load/save utilities (contains robust parsing/fallback)
- [exceptions.py](C:/TYPE/projects/library_management_system/exceptions.py) — Custom exceptions used across the app
- [books.csv](C:/TYPE/projects/library_management_system/books.csv) — Sample book data
- [members.csv](C:/TYPE/projects/library_management_system/members.csv) — Sample member data
- [issue_records.csv](C:/TYPE/projects/library_management_system/issue_records.csv) — Sample issue records

## CSV format and notes

The code expects CSV files with header fields. The project includes defensive parsing in [file_handler.py](C:/TYPE/projects/library_management_system/file_handler.py):

- Header names and values are trimmed (leading/trailing whitespace removed).
- If standard csv.DictReader parsing fails for a row (for example because a field contains unquoted commas), a heuristic fallback parser attempts to reconstruct fields by treating the last columns as `ISBN`, `TotalCopies`, `AvailableCopies` and assembling `Title`/`Author` heuristically.
- Malformed lines that cannot be parsed are skipped with a warning instead of causing the program to crash.

For best results, ensure CSV fields that contain commas are quoted. Example header for books.csv:

```
BookID,Title,Author,Genre,ISBN,TotalCopies,AvailableCopies
```

## Requirements

- Python 3.8+
- No external packages required (uses Python stdlib csv, datetime, etc.)

## Run the application

Open a terminal in the project root and run:

Windows (PowerShell / cmd):

    python main.py

Follow the interactive menu to add books/members or issue/return books.

## Known issues & background

- The code previously crashed when CSV headers contained trailing spaces or when rows had unquoted commas. A fix was added to [file_handler.py](C:/TYPE/projects/library_management_system/file_handler.py) to normalize headers/values and to fall back to a line-based parser for malformed rows.
- If the fallback parser issues warnings about skipped lines, consider cleaning or re-exporting the CSV with proper quoting.

## Contributing

Contributions are welcome. Suggested improvements:

- Replace CSV persistence with a small database (SQLite) for robustness.
- Add proper unit tests and a CI workflow.
- Improve CSV parsing heuristics or fix the source CSV files.

## License

This repository currently has no license file. Add a LICENSE if you want to set terms for reuse.

---

If you want, I can also:
- Open malformed CSV lines and show which ones were skipped
- Add a quick start script or a requirements file
- Create a GitHub release / PR template

