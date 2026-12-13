"""사용법: python check.py A  /  B  /  C  /  all. 다른 팀원의 함수는 호출하지 않습니다."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from PIL import Image


def check_a():
    from main import collect_photos
    with TemporaryDirectory() as folder:
        root = Path(folder)
        assert list(collect_photos(root)) == [], "빈 폴더는 빈 목록이어야 합니다."
        for filename in ("2.PNG", "01.jpg", "10.Jpeg", "memo.txt", "04.gif"):
            (root / filename).touch()
        (root / "00.jpg").mkdir()
        result = list(collect_photos(root))
        assert result == [root / n for n in ("01.jpg", "2.PNG", "10.Jpeg")], (
            "사진 파일만 골라 이름순으로 Path 목록을 반환하세요."
        )


def check_b():
    from enhance import enhance
    source = Image.new("RGB", (8, 4), (80, 105, 105))
    source.paste((200, 205, 210), (4, 0, 8, 4))
    source.getexif()[274] = 6
    result = enhance(source)
    assert result.size == (4, 8), "EXIF의 회전 정보를 먼저 반영하세요."
    assert result.mode == "RGB", "마지막에 RGB로 변환하세요."
    levels = result.getextrema()
    assert levels == ((0, 255),) * 3, "흑백 보정 후 명암 범위를 넓혀 주세요."
    assert all(r == g == b for r, g, b in (result.getpixel((1, y)) for y in range(8))), (
        "컬러가 남았습니다."
    )


    rgba = Image.new("RGBA", (2, 1), (0, 0, 0, 0))
    rgba.putpixel((1, 0), (250, 55, 40, 255))
    saved = enhance(rgba, color=True)
    assert saved.getpixel((0, 0)) == (255, 255, 255), "투명 배경 처리 오류"
    assert saved.getpixel((1, 0)) == (250, 55, 40), "컬러 보존 오류"


def check_c():
    from export_pdf import build_page, save_pdf
    from PIL import ImageOps
    pages = []
    for size in [(800, 400), (400, 800)]:
        page = build_page(Image.new("RGB", size, "black"))
        assert page.mode == "RGB" and page.size == (1240, 1754), "RGB 페이지 크기를 확인하세요."
        bounds = ImageOps.invert(page).getbbox()
        assert bounds, "사진을 붙이지 않았습니다."
        l, t, r, b = bounds
        assert min(l, t, 1240 - r, 1754 - b) >= 50, "여백은 최소 50px입니다."
        assert abs(l + r - 1240) <= 1 and abs(t + b - 1754) <= 1, "가운데 정렬하세요."
        assert (r - l, b - t) in [(1140, 570), (827, 1654)], "크기와 종횡비를 확인하세요."
        pages.append(page)
    with TemporaryDirectory() as folder:
        path = Path(folder) / "test.pdf"
        save_pdf(pages, path)
        assert path.read_bytes().startswith(b"%PDF"), "PDF 형식을 확인하세요."


if __name__ == "__main__":
    checks = {"A": check_a, "B": check_b, "C": check_c}
    role = sys.argv[1].upper() if len(sys.argv) == 2 else ""
    if role not in (*checks, "ALL"):
        sys.exit("사용법: python check.py A 또는 B, C, all")
    for key in (checks if role == "ALL" else [role]):
        try:
            checks[key]()
        except (NotImplementedError, AssertionError) as error:
            sys.exit(f"{key} 확인 필요: {error}")
        print(f"PASS {key}")
