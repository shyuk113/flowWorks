import hashlib
import re
import unicodedata
from pathlib import Path

from pypdf import PdfReader

from ingest.models import LoadedDocument, Page


def _normalize(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    text = text.replace("\x00", "")
    # PDF 폰트 기호가 깨진 사용자 정의 영역(PUA) 문자 제거
    text = re.sub(r"[-]", "", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    # 줄 끝 공백 제거 (공백만 있던 줄은 빈 줄이 됨)
    text = "\n".join(line.rstrip() for line in text.split("\n"))
    # 연속된 빈 줄은 하나로 (문단 구분은 유지)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def _title_from_filename(path: Path) -> str:
    # "위원회_관리_규정_20260703" -> "위원회 관리 규정"
    stem = re.sub(r"_\d{8}$", "", path.stem)
    return stem.replace("_", " ").strip()


def load_pdf(path: Path) -> LoadedDocument:
    data = path.read_bytes()
    reader = PdfReader(path)
    pages = [
        Page(page_no=i, text=_normalize(p.extract_text() or ""))
        for i, p in enumerate(reader.pages, start=1)
    ]
    return LoadedDocument(
        title=_title_from_filename(path),
        source_path=str(path),
        sha256=hashlib.sha256(data).hexdigest(),
        pages=pages,
    )