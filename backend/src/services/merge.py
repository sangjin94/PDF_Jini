from __future__ import annotations

from pathlib import Path
from typing import Iterable, List

from pypdf import PdfReader, PdfWriter


def merge_pdfs(source_paths: Iterable[Path], output_path: Path) -> Path:
    """Merge PDFs in the order provided and write to output_path."""
    writer = PdfWriter()
    sources: List[Path] = [Path(path) for path in source_paths]
    if not sources:
        raise ValueError("At least one source PDF is required to merge.")

    for source in sources:
        reader = PdfReader(str(source))
        for page in reader.pages:
            writer.add_page(page)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("wb") as output_file:
        writer.write(output_file)

    return output_path
