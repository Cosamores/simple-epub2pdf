"""
engine.py
Conversion logic for EPUB <-> PDF
"""
import io
import os
import tempfile
import zipfile
from typing import Optional
import ebooklib
from ebooklib import epub
from ebooklib.epub import EpubBook, EpubHtml
from weasyprint import HTML
import fitz  # PyMuPDF


class ConversionError(Exception):
    pass


def epub_to_pdf(epub_path: str) -> bytes:
    """
    Convert EPUB file to PDF. Returns PDF as bytes.
    """
    try:
        # Read EPUB as zip and extract HTML/XHTML documents
        html_parts = []
        try:
            with zipfile.ZipFile(epub_path, 'r') as zf:
                for name in zf.namelist():
                    lname = name.lower()
                    if lname.endswith('.xhtml') or lname.endswith('.html') or lname.endswith('.htm'):
                        try:
                            raw = zf.read(name)
                            try:
                                content = raw.decode('utf-8')
                            except Exception:
                                content = raw.decode('utf-8', errors='ignore')
                            html_parts.append(content)
                        except Exception:
                            continue
        except zipfile.BadZipFile as e:
            raise ConversionError(f'Invalid EPUB (not a zip): {e}')

        if not html_parts:
            raise ConversionError('No HTML/XHTML content found in EPUB')

        html_content = '\n'.join(html_parts)
        pdf_bytes = HTML(string=html_content).write_pdf()
        if pdf_bytes is None:
            raise ConversionError('WeasyPrint failed to produce PDF bytes')
        return pdf_bytes
    except ConversionError:
        raise
    except Exception as e:
        raise ConversionError(f"EPUB to PDF failed: {e}")


def pdf_to_epub(pdf_path: str) -> bytes:
    """
    Convert PDF file to EPUB. Returns EPUB as bytes.
    """
    try:
        doc = fitz.open(pdf_path)
        book = epub.EpubBook()
        book.set_title(os.path.basename(pdf_path))
        book.set_language('en')
        chapters = []

        for page_num in range(doc.page_count):
            page = doc.load_page(page_num)
            text_html = page.get_text('html')
            if text_html is None:
                continue
            # ebooklib accepts bytes content for EpubHtml
            if isinstance(text_html, str):
                content = text_html.encode('utf-8')
            else:
                content = text_html

            chapter = EpubHtml(title=f'Page {page_num+1}', file_name=f'page_{page_num+1}.xhtml', content=content)
            chapters.append(chapter)
            book.add_item(chapter)

        if not chapters:
            raise ConversionError('No text/pages extracted from PDF')

        book.spine = [c for c in chapters]

        # write_epub requires a filename; write to temp file then read bytes
        with tempfile.NamedTemporaryFile(suffix='.epub', delete=False) as tmp:
            tmp_path = tmp.name
        try:
            epub.write_epub(tmp_path, book)
            with open(tmp_path, 'rb') as f:
                data = f.read()
            if data is None:
                raise ConversionError('Failed to read generated EPUB')
            return data
        finally:
            try:
                os.remove(tmp_path)
            except Exception:
                pass
    except ConversionError:
        raise
    except Exception as e:
        raise ConversionError(f"PDF to EPUB failed: {e}")