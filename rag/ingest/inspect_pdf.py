import sys
from collections import Counter
from pathlib import Path

from ingest.loaders.pdf import load_pdf


def main() -> None:
    if len(sys.argv) != 2:
        print("usage: python -m ingest.inspect_pdf <pdf 경로>")
        sys.exit(1)

    doc = load_pdf(Path(sys.argv[1]))
    total = len(doc.pages)
    print(f"[{doc.title}] 총 {total}페이지")

    # 1. 페이지별 글자 수 (적으면 스캔본 의심)
    print("\n== 페이지별 글자 수")
    for page in doc.pages:
        mark = "  <- 거의 비어 있음" if len(page.text) < 50 else ""
        print(f"p{page.page_no:>3}: {len(page.text):>5}자{mark}")

    # 2. 앞부분 미리보기 (띄어쓰기·깨짐 확인)
    print("\n== 앞 3페이지 미리보기")
    for page in doc.pages[:3]:
        print(f"--- p{page.page_no}")
        print(page.text[:300])

    # 3. 머리말·꼬리말 후보 (절반 이상 페이지에서 반복되는 첫/마지막 줄)
    lines = Counter()
    for page in doc.pages:
        page_lines = page.text.splitlines()
        if page_lines:
            lines.update({page_lines[0], page_lines[-1]})

    repeated = [(line, count) for line, count in lines.most_common(10) if count >= total / 2]
    print("\n== 반복되는 줄 (머리말·꼬리말 후보)")
    if repeated:
        for line, count in repeated:
            print(f"{count:>3}회: {line!r}")
    else:
        print("없음")


if __name__ == "__main__":
    main()