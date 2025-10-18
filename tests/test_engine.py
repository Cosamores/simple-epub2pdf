import os
import io
import tempfile
from engine import epub_to_pdf, pdf_to_epub
from ebooklib import epub
from reportlab.pdfgen import canvas


def create_minimal_epub(path):
    book = epub.EpubBook()
    book.set_title('Test')
    book.set_language('en')
    c = epub.EpubHtml(title='Intro', file_name='intro.xhtml', content=b'<h1>Hello</h1><p>Test</p>')
    book.add_item(c)
    book.spine = [c]
    epub.write_epub(path, book)


def create_minimal_pdf(path):
    c = canvas.Canvas(path)
    c.drawString(100, 750, 'Hello PDF')
    c.showPage()
    c.save()


def test_epub_to_pdf():
    with tempfile.NamedTemporaryFile(suffix='.epub', delete=False) as tmp:
        tmp_path = tmp.name
    try:
        create_minimal_epub(tmp_path)
        pdf_bytes = epub_to_pdf(tmp_path)
        assert isinstance(pdf_bytes, (bytes, bytearray))
        assert len(pdf_bytes) > 100
    finally:
        os.remove(tmp_path)


def test_pdf_to_epub():
    with tempfile.NamedTemporaryFile(suffix='.pdf', delete=False) as tmp:
        tmp_path = tmp.name
    try:
        create_minimal_pdf(tmp_path)
        epub_bytes = pdf_to_epub(tmp_path)
        assert isinstance(epub_bytes, (bytes, bytearray))
        assert len(epub_bytes) > 100
    finally:
        os.remove(tmp_path)
