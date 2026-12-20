"""Create a print-ready booklet from a PDF."""
from __future__ import annotations

import argparse
import os
import sys
import tempfile
from pathlib import Path
from typing import Sequence

from pypdf import PdfReader, PdfWriter
from pypdf.errors import PdfReadError


def booklet_page_order(page_count: int) -> list[int | None]:
    """Return zero-based booklet order; None marks a page to be left blank."""
    if page_count < 0:
        raise ValueError("Количество страниц не может быть отрицательным.")
    if page_count == 0:
        return []
    padded = ((page_count + 3) // 4) * 4
    order = []
    for sheet in range(padded // 4):
        first, last = sheet * 2, padded - 1 - sheet * 2
        order.extend((last, first, first + 1, last - 1))
    return [index if index < page_count else None for index in order]


def pdf_to_booklet(input_pdf: str | os.PathLike[str],
                   output_pdf: str | os.PathLike[str],
                   *, password: str | None = None) -> int:
    """Convert a PDF and atomically save it; return the resulting page count."""
    source, destination = Path(input_pdf).expanduser(), Path(output_pdf).expanduser()
    if not source.is_file():
        raise FileNotFoundError(f"Входной файл не найден: {source}")
    if source.resolve() == destination.resolve():
        raise ValueError("Входной и выходной файлы должны отличаться.")
    if destination.exists() and destination.is_dir():
        raise IsADirectoryError(f"Путь вывода является папкой: {destination}")
    if not destination.parent.is_dir():
        raise FileNotFoundError(f"Папка для выходного файла не существует: {destination.parent}")

    reader = PdfReader(str(source), strict=False)
    if reader.is_encrypted and (password is None or not reader.decrypt(password)):
        raise ValueError("PDF защищён паролем. Укажите корректный пароль через --password.")
    count = len(reader.pages)
    if count == 0:
        raise ValueError("В PDF нет страниц.")

    writer = PdfWriter()
    first_page = reader.pages[0]
    for index in booklet_page_order(count):
        if index is None:
            writer.add_blank_page(width=float(first_page.mediabox.width),
                                  height=float(first_page.mediabox.height))
        else:
            writer.add_page(reader.pages[index])
    if reader.metadata:
        writer.add_metadata({str(k): str(v) for k, v in reader.metadata.items()
                             if k and v is not None})

    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(mode="wb", suffix=".pdf",
                prefix=f".{destination.name}.", dir=str(destination.parent),
                delete=False) as stream:
            temp_name = stream.name
            writer.write(stream)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, destination)
    finally:
        if temp_name and os.path.exists(temp_name):
            os.unlink(temp_name)
    return len(booklet_page_order(count))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pdf2book",
        description="Подготовка PDF к двусторонней печати в виде брошюры.",
        epilog="Для печати выберите двусторонний режим и переворот по короткому краю.")
    parser.add_argument("input_pdf", type=Path, help="исходный PDF-файл")
    parser.add_argument("output_pdf", type=Path, help="путь для готовой брошюры")
    parser.add_argument("--password", help="пароль для зашифрованного PDF")
    parser.add_argument("--version", action="version", version="PDF2Book 1.0.0")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        count = pdf_to_booklet(args.input_pdf, args.output_pdf, password=args.password)
    except (OSError, ValueError, PdfReadError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    print(f"Готово: {args.output_pdf} — {count} страниц.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
