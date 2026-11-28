"""규정 문서를 본문 / 부칙 / 별표 / 별지 구간으로 나눈다.

한국 규정은 보통 본문 → 부칙(개정 이력) → 별표 → 별지 서식 순서로 이어진다.
줄 맨 앞에 나오는 머리 표시만 구간 시작으로 보고, 본문 속 "별표1 중 ..." 같은 언급은 무시한다.
"""

import re
from dataclasses import dataclass

BODY = "body"
ADDENDUM = "addendum"   # 부칙
TABLE = "table"         # 별표
FORM = "form"           # 별지 서식

_HEADERS = [
    (ADDENDUM, re.compile(r"^부\s*칙\s*(\(.*)?$")),
    (TABLE, re.compile(r"^<\s*별표\s*\d+\s*>")),
    (FORM, re.compile(r"^[<\[]\s*별지\s*제\s*\d+\s*호\s*서식")),
]


@dataclass(frozen=True)
class Section:
    kind: str
    start: int   # 텍스트 기준 [start, end)
    end: int


def split_sections(text: str) -> list[Section]:
    sections: list[Section] = []
    kind, start = BODY, 0
    offset = 0
    for line in text.splitlines(keepends=True):
        stripped = line.strip()
        new_kind = next((k for k, p in _HEADERS if p.match(stripped)), None)
        if new_kind and new_kind != kind:
            if offset > start:
                sections.append(Section(kind, start, offset))
            kind, start = new_kind, offset
        offset += len(line)
    if len(text) > start:
        sections.append(Section(kind, start, len(text)))
    return sections
