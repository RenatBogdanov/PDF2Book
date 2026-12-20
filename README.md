# PDF2Book

**PDF2Book** is a lightweight Python utility that prepares PDF documents for saddle-stitched booklet printing.

It reorders pages into booklet imposition order and inserts blank pages when needed so the final page count is a multiple of four.

[English](README.md) · [Русский](README.ru.md) · [Español](README.es.md)

## Features

- Correct page ordering for booklet printing.
- Automatic padding to the next multiple of four pages.
- Preserves source PDF metadata.
- Supports password-protected PDFs.
- Atomic output writing helps prevent partially written files.
- Clear error messages and non-zero exit codes for scripting.

## Requirements

- Python 3.10 or newer.
- [pypdf](https://pypi.org/project/pypdf/).

## Installation

Install from source:

```bash
git clone https://github.com/RenatBogdanov/PDF2Book.git
cd PDF2Book
python -m pip install .
```

Or install the dependency directly:

```bash
python -m pip install -r requirements.txt
```

## Usage

```bash
pdf2book input.pdf booklet.pdf
```

You can also run the script without installing the package:

```bash
python pdf2book.py input.pdf booklet.pdf
```

For an encrypted PDF:

```bash
pdf2book input.pdf booklet.pdf --password "your-password"
```

Show all available options:

```bash
pdf2book --help
```

## How page imposition works

For an eight-page document, the output PDF uses this page sequence:

| Sheet | Side | Left page | Right page |
| --- | --- | ---: | ---: |
| 1 | Outside | 8 | 1 |
| 1 | Inside | 2 | 7 |
| 2 | Outside | 6 | 3 |
| 2 | Inside | 4 | 5 |

The resulting sequence is `8, 1, 2, 7, 6, 3, 4, 5`. A five-page source document is padded with three blank pages to make eight pages.

> **Note:** PDF2Book only reorders PDF pages. It does not place multiple document pages on one physical sheet (N-up layout), nor does it scale pages to paper size. In your printer settings, enable duplex printing and choose the appropriate binding/flip option (often short-edge flip). The exact setting depends on your printer and driver.

## Development and tests

Install in editable mode:

```bash
python -m pip install -e .
```

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the tests on Python 3.10, 3.11, and 3.13.

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE).
