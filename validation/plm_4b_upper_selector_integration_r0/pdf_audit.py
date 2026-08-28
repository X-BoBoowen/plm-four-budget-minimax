from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

from pypdf import PdfReader


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def inspect(path: Path) -> dict[str, object]:
    reader = PdfReader(path)
    texts = [(page.extract_text() or "") for page in reader.pages]
    references_pages = [i + 1 for i, text in enumerate(texts) if "References" in text]
    appendix_pages = [
        i + 1
        for i, text in enumerate(texts)
        if "Proofs for the upper bounds" in text
        or "UPPER BOUNDS" in text.upper()
    ]
    return {
        "path": str(path.resolve()),
        "sha256": sha256(path),
        "bytes": path.stat().st_size,
        "pages": len(reader.pages),
        "metadata": {str(k): str(v) for k, v in (reader.metadata or {}).items()},
        "references_pages": references_pages,
        "upper_appendix_pages": appendix_pages,
        "page_text_hashes": [hashlib.sha256(text.encode("utf-8")).hexdigest().upper() for text in texts],
    }


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("usage: pdf_audit.py MASTER.pdf CANDIDATE.pdf")
    master = inspect(Path(sys.argv[1]))
    candidate = inspect(Path(sys.argv[2]))
    result = {
        "master": master,
        "candidate": candidate,
        "pdf_bytes_identical": Path(sys.argv[1]).read_bytes() == Path(sys.argv[2]).read_bytes(),
        "page_text_identical": master["page_text_hashes"] == candidate["page_text_hashes"],
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
