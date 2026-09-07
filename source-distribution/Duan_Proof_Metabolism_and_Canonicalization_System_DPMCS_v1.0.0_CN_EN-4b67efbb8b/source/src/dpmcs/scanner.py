from __future__ import annotations

import hashlib
import io
import os
import re
import zipfile
from pathlib import Path, PurePosixPath
from typing import Dict, Iterable, List, Tuple

from .model import ArtifactRecord


FORMAL_EXTS = {".lean", ".v", ".agda", ".thy", ".isabelle", ".hol", ".rocq"}
SOURCE_EXTS = {".py", ".js", ".ts", ".java", ".cpp", ".c", ".h", ".rs", ".go", ".sh"}
DOC_EXTS = {".md", ".txt", ".rst", ".tex", ".docx", ".pdf", ".html", ".htm"}
DATA_EXTS = {".json", ".jsonl", ".yaml", ".yml", ".csv", ".tsv", ".xml"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".svg", ".webp", ".gif"}
ARCHIVE_EXTS = {".zip", ".tar", ".gz", ".tgz", ".7z"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def classify_path(path: str) -> str:
    lowered = path.lower()
    name = PurePosixPath(path).name.lower()
    ext = PurePosixPath(path).suffix.lower()
    if name.startswith("readme"):
        return "readme"
    if "license" in name or "notice" in name:
        return "license"
    if ext in FORMAL_EXTS:
        return "formal-proof"
    if ext in SOURCE_EXTS:
        return "source"
    if ext in DOC_EXTS:
        return "documentation"
    if ext in DATA_EXTS:
        return "structured-data"
    if ext in IMAGE_EXTS:
        return "image"
    if ext in ARCHIVE_EXTS:
        return "archive"
    if "test" in lowered or "qa" in lowered or "verification" in lowered:
        return "verification"
    if "certificate" in lowered or "proof" in lowered:
        return "certificate-or-proof"
    return "other"


def _read_file(path: Path) -> bytes:
    with path.open("rb") as fh:
        return fh.read()


def scan_directory(root: Path) -> List[ArtifactRecord]:
    records: List[ArtifactRecord] = []
    for path in sorted(root.rglob("*")):
        if path.is_file():
            data = _read_file(path)
            rel = path.relative_to(root).as_posix()
            records.append(
                ArtifactRecord(
                    path=rel,
                    size_bytes=len(data),
                    sha256=sha256_bytes(data),
                    category=classify_path(rel),
                    container="filesystem",
                )
            )
    return records


def scan_zip(path: Path) -> Tuple[List[ArtifactRecord], List[str]]:
    records: List[ArtifactRecord] = []
    warnings: List[str] = []
    with zipfile.ZipFile(path) as zf:
        for info in sorted(zf.infolist(), key=lambda item: item.filename):
            if info.is_dir():
                continue
            pure = PurePosixPath(info.filename)
            if pure.is_absolute() or ".." in pure.parts:
                warnings.append(f"unsafe archive path skipped: {info.filename}")
                continue
            data = zf.read(info)
            records.append(
                ArtifactRecord(
                    path=pure.as_posix(),
                    size_bytes=len(data),
                    sha256=sha256_bytes(data),
                    category=classify_path(pure.as_posix()),
                    container=path.name,
                )
            )
    return records, warnings


def scan_target(target: Path) -> Tuple[List[ArtifactRecord], List[str]]:
    if target.is_dir():
        return scan_directory(target), []
    if target.is_file() and target.suffix.lower() == ".zip":
        return scan_zip(target)
    if target.is_file():
        data = _read_file(target)
        return [
            ArtifactRecord(
                path=target.name,
                size_bytes=len(data),
                sha256=sha256_bytes(data),
                category=classify_path(target.name),
                container="filesystem",
            )
        ], []
    raise FileNotFoundError(str(target))


def artifact_summary(records: Iterable[ArtifactRecord]) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for record in records:
        counts[record.category] = counts.get(record.category, 0) + 1
    return dict(sorted(counts.items()))


def detect_zip_monolith(records: Iterable[ArtifactRecord]) -> bool:
    records = list(records)
    root_archives = [r for r in records if r.category == "archive" and "/" not in r.path]
    explorable = [r for r in records if r.category in {"source", "formal-proof", "structured-data", "verification", "certificate-or-proof"}]
    return bool(root_archives) and not explorable


def find_readme_text(target: Path) -> str:
    candidates: List[Path] = []
    if target.is_dir():
        for name in ("README.md", "README_CN.md", "README_EN.md", "README.txt"):
            candidate = target / name
            if candidate.exists():
                candidates.append(candidate)
        if not candidates:
            candidates.extend([p for p in target.glob("README*") if p.is_file()])
        if candidates:
            return candidates[0].read_text(encoding="utf-8", errors="replace")
    if target.is_file() and target.suffix.lower() == ".zip":
        with zipfile.ZipFile(target) as zf:
            names = sorted(name for name in zf.namelist() if PurePosixPath(name).name.lower().startswith("readme"))
            if names:
                return zf.read(names[0]).decode("utf-8", errors="replace")
    return ""


def safe_explode_zip(zip_path: Path, output_dir: Path) -> List[str]:
    output_dir.mkdir(parents=True, exist_ok=True)
    extracted: List[str] = []
    with zipfile.ZipFile(zip_path) as zf:
        for info in zf.infolist():
            if info.is_dir():
                continue
            pure = PurePosixPath(info.filename)
            if pure.is_absolute() or ".." in pure.parts:
                continue
            destination = output_dir.joinpath(*pure.parts)
            destination.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, destination.open("wb") as dst:
                dst.write(src.read())
            extracted.append(destination.relative_to(output_dir).as_posix())
    return extracted
