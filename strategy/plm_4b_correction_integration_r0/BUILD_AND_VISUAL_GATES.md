# Build and visual gates

Freeze time: `2026-08-24T16:39:15.0821101+08:00`.  Status: `FROZEN`.

Each Master-R4 and Candidate-C2 build must complete from a clean auxiliary state with exit code zero and have:

- zero LaTeX errors;
- zero undefined citations or references;
- zero duplicate labels or multiply-defined destinations;
- zero overfull and zero underfull boxes;
- a bibliography followed by appendices;
- readable figures, tables, equations, footnotes, headers, and page numbers;
- no clipped, overlapping, missing, corrupted, or black-block content.

Every PDF page must be rendered to PNG and inspected.  Page count and PDF SHA-256 are recorded.  Candidate-C2 additionally requires: official ICLR 2027 template; at most nine numbered main-text pages with references excluded; anonymous review mode; no local paths or identity metadata; accurate AI-use and reproducibility statements; included figure source if claimed.

The build and visual gates cannot excuse a scientific failure.  Candidate-C2 is not created until the Master-R4 scientific-source freeze passes.

