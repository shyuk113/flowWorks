"""기준선 청커: 글자 수 기준 고정 길이 + overlap.

구간(본문/부칙/별표/별지)을 넘나드는 chunk는 만들지 않는다.
그래야 chunk마다 section 값이 하나로 정해지고, "부칙 제외" 같은 실험이 가능하다.
"""

from dataclasses import dataclass

from ingest.models import Chunk, LoadedDocument
from ingest.sections import split_sections


@dataclass(frozen=True)
class FixedSizeChunker:
    size: int = 800
    overlap: int = 100

    def __post_init__(self) -> None:
        if not 0 <= self.overlap < self.size:
            raise ValueError("overlap은 0 이상, size 미만이어야 합니다")

    @property
    def name(self) -> str:
        return f"fixed_{self.size}_{self.overlap}"

    def chunk(self, doc: LoadedDocument) -> list[Chunk]:
        text = doc.full_text
        chunks: list[Chunk] = []
        for section in split_sections(text):
            pos = section.start
            while pos < section.end:
                end = min(pos + self.size, section.end)
                piece = text[pos:end]
                # 앞뒤 공백을 잘라도 원문 위치가 맞도록 offset을 함께 조정
                lead = len(piece) - len(piece.lstrip())
                content = piece.strip()
                if content:
                    start = pos + lead
                    stop = start + len(content)
                    chunks.append(
                        Chunk(
                            chunk_index=len(chunks),
                            section=section.kind,
                            content=content,
                            char_start=start,
                            char_end=stop,
                            page_start=doc.page_at(start),
                            page_end=doc.page_at(stop - 1),
                        )
                    )
                if end == section.end:
                    break
                pos = end - self.overlap
        return chunks
