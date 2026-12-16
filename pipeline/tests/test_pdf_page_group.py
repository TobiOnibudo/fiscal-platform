from pathlib import Path

import pytest
from pypdf import PdfReader, PdfWriter

from fiscal_pipeline.live_extraction import prepare_page_group


def test_prepare_page_group_extracts_only_requested_page(tmp_path: Path) -> None:
    source = tmp_path / "source.pdf"
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=300)
    writer.add_blank_page(width=400, height=500)
    with source.open("wb") as stream:
        writer.write(stream)

    result = prepare_page_group(source, tmp_path / "output", "income", 2)

    pages = PdfReader(result).pages
    assert len(pages) == 1
    assert float(pages[0].mediabox.width) == 400
    assert float(pages[0].mediabox.height) == 500
    with pytest.raises(ValueError, match="outside"):
        prepare_page_group(source, tmp_path / "output", "income", 3)
