from bisect import bisect_right
from dataclasses import dataclass, field
from functools import cached_property

PAGE_SEPARATOR = "\n\n"


@dataclass(frozen=True)
class Page:
    page_no: int          # 1부터 시작
    text: str


@dataclass
class LoadedDocument:
    title: str
    source_path: str
    sha256: str
    pages: list[Page] = field(default_factory=list)

    @cached_property
    def _joined(self) -> tuple[str, list[int]]:
        starts: list[int] = []
        parts: list[str] = []
        offset = 0
        for page in self.pages:
            starts.append(offset)
            parts.append(page.text)
            offset += len(page.text) + len(PAGE_SEPARATOR)
        return PAGE_SEPARATOR.join(parts), starts

    @property
    def full_text(self) -> str:
        """모든 페이지를 이어 붙인 텍스트. chunk의 char_start/char_end는 이 문자열 기준."""
        return self._joined[0]

    def page_at(self, offset: int) -> int:
        """full_text의 문자 위치가 속한 페이지 번호."""
        starts = self._joined[1]
        return self.pages[bisect_right(starts, offset) - 1].page_no


@dataclass(frozen=True)
class Chunk:
    chunk_index: int
    section: str          # body | addendum | table | form
    content: str
    char_start: int       # full_text 기준 [char_start, char_end)
    char_end: int
    page_start: int
    page_end: int
