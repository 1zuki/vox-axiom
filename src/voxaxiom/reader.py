"""Small, inspectable document reader primitives for the notebook demo."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Segment:
    """A source-linked document segment and its review status."""

    index: int
    source: str
    kind: str
    spoken: str
    status: str
    notes: tuple[str, ...] = ()

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)


def extract_pdf_text(path: str | Path) -> str:
    """Extract page text with pypdf, keeping page boundaries visible."""

    try:
        from pypdf import PdfReader
    except ImportError as exc:  # pragma: no cover - exercised in the notebook
        raise RuntimeError("Install pypdf before reading a PDF.") from exc

    pages = PdfReader(str(path)).pages
    text = []
    for page_number, page in enumerate(pages, 1):
        page_text = page.extract_text() or ""
        text.append(f"[Page {page_number}]\n{page_text.strip()}")
    return "\n\n".join(text).strip()


def extract_glossary(text: str) -> dict[str, str]:
    """Capture only explicit definition phrases from prose.

    This deliberately does not infer a meaning from a symbol's letter alone.
    """

    glossary: dict[str, str] = {}
    patterns = (
        r"\b([A-Za-z][A-Za-z0-9_]*|[μρσωΔ∂∇])\s+(?:is|denotes|represents|means)\s+([^.;\n]+)",
        r"\bwhere\s+([A-Za-z][A-Za-z0-9_]*|[μρσωΔ∂∇])\s+is\s+([^.;\n]+)",
    )
    for pattern in patterns:
        for symbol, meaning in re.findall(pattern, text, flags=re.IGNORECASE):
            glossary[symbol] = meaning.strip()
    return glossary


def split_document(text: str) -> list[tuple[str, str]]:
    """Split non-empty lines into prose or equation candidates."""

    segments = []
    for raw in text.splitlines():
        source = " ".join(raw.split()).strip()
        if not source or source.startswith("[Page "):
            continue
        kind = "equation" if ("=" in source or "$" in source) else "prose"
        segments.append((kind, source))
    return segments


def build_transcript(text: str, glossary: dict[str, str] | None = None) -> list[Segment]:
    """Create a conservative transcript plan with explicit review flags."""

    glossary = glossary or extract_glossary(text)
    result = []
    for index, (kind, source) in enumerate(split_document(text), 1):
        if kind == "prose":
            result.append(Segment(index, source, kind, source, "supported"))
            continue

        defined = [f"{symbol} = {meaning}" for symbol, meaning in glossary.items() if symbol in source]
        notes = tuple(defined)
        spoken = f"Equation: {source}."
        if defined:
            spoken += " In this document, " + "; ".join(defined) + "."
        status = "review_required" if not defined else "context_available"
        result.append(Segment(index, source, kind, spoken, status, notes))
    return result
