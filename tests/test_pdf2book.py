import tempfile
import unittest
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pdf2book import booklet_page_order, pdf_to_booklet


class BookletOrderTests(unittest.TestCase):
    def test_four_pages(self):
        self.assertEqual(booklet_page_order(4), [3, 0, 1, 2])

    def test_eight_pages(self):
        self.assertEqual(booklet_page_order(8), [7, 0, 1, 6, 5, 2, 3, 4])

    def test_padding(self):
        self.assertEqual(booklet_page_order(1), [None, 0, None, None])
        self.assertEqual(booklet_page_order(3), [None, 0, 1, 2])
        self.assertEqual(booklet_page_order(5), [None, 0, 1, None, None, 2, 3, 4])

    def test_invalid_counts(self):
        self.assertEqual(booklet_page_order(0), [])
        with self.assertRaises(ValueError):
            booklet_page_order(-1)


class ConversionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "source.pdf"
        writer = PdfWriter()
        for _ in range(5):
            writer.add_blank_page(width=612, height=792)
        with self.source.open("wb") as stream:
            writer.write(stream)

    def tearDown(self):
        self.temp.cleanup()

    def test_conversion_pads_to_multiple_of_four(self):
        output = self.root / "booklet.pdf"
        self.assertEqual(pdf_to_booklet(self.source, output), 8)
        self.assertEqual(len(PdfReader(output).pages), 8)

    def test_refuses_to_overwrite_source(self):
        with self.assertRaises(ValueError):
            pdf_to_booklet(self.source, self.source)

    def test_missing_source(self):
        with self.assertRaises(FileNotFoundError):
            pdf_to_booklet(self.root / "missing.pdf", self.root / "out.pdf")


if __name__ == "__main__":
    unittest.main()
