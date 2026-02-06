from __future__ import annotations

from pathlib import Path
from typing import Iterable, List, Optional
from zipfile import ZIP_DEFLATED, ZipFile


def package_results(
    files: Iterable[Path],
    zip_output_path: Optional[Path] = None,
    base_url: Optional[str] = None,
) -> dict:
    """Package result files into a zip or return downloadable URLs.

    If zip_output_path is provided, a zip archive is created and returned.
    Otherwise, the function returns a list of file paths or URLs.
    """
    file_list: List[Path] = [Path(path) for path in files]
    if not file_list:
        raise ValueError("At least one file is required to package results.")

    if zip_output_path:
        zip_output_path.parent.mkdir(parents=True, exist_ok=True)
        with ZipFile(zip_output_path, "w", compression=ZIP_DEFLATED) as zip_file:
            for file_path in file_list:
                zip_file.write(file_path, arcname=file_path.name)
        return {
            "mode": "zip",
            "zip_path": str(zip_output_path),
        }

    if base_url:
        urls = [f"{base_url.rstrip('/')}/{path.name}" for path in file_list]
        return {
            "mode": "urls",
            "files": urls,
        }

    return {
        "mode": "paths",
        "files": [str(path) for path in file_list],
    }
