from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List

from pypdf import PdfReader, PdfWriter


@dataclass(frozen=True)
class SplitRule:
    """Defines the output filename and page range for a split segment."""

    filename: str
    start_page: int
    end_page: int

    def validate(self, total_pages: int) -> None:
        if self.start_page < 1 or self.end_page < 1:
            raise ValueError("Page numbers must be 1-based and positive.")
        if self.start_page > self.end_page:
            raise ValueError("start_page cannot exceed end_page.")
        if self.end_page > total_pages:
            raise ValueError(
                f"end_page {self.end_page} exceeds total pages {total_pages}."
            )


def split_pdf(
    source_path: Path,
    rules: Iterable[SplitRule],
    output_dir: Path,
) -> List[Path]:
    """Split a PDF into multiple files based on page ranges."""
    reader = PdfReader(str(source_path))
    total_pages = len(reader.pages)
    output_dir.mkdir(parents=True, exist_ok=True)

    outputs: List[Path] = []
    for rule in rules:
        rule.validate(total_pages)
        writer = PdfWriter()
        for page_number in range(rule.start_page - 1, rule.end_page):
            writer.add_page(reader.pages[page_number])

        output_path = output_dir / rule.filename
        with output_path.open("wb") as output_file:
            writer.write(output_file)
        outputs.append(output_path)

    return outputs
