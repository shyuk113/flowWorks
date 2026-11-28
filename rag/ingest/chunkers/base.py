from typing import Protocol

from ingest.models import Chunk, LoadedDocument


class Chunker(Protocol):
    @property
    def name(self) -> str:
        """rag_chunk.strategy에 저장되는 전략 이름 (예: fixed_800_100)."""
        ...

    def chunk(self, doc: LoadedDocument) -> list[Chunk]: ...
