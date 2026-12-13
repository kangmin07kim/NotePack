"""NotePack: 한 폴더의 필기 사진을 번호 순서대로 PDF로 묶습니다."""
import argparse
import re
from pathlib import Path

from PIL import Image

from enhance import enhance
from export_pdf import build_page, save_pdf

ROOT = Path(__file__).resolve().parent


def number_key(path):
    """파일명의 숫자는 크기 순으로 비교합니다. 단어 사이의 숫자도 처리합니다."""
    parts = re.split(r"(\d+)", path.name.casefold())
    return [int(part) if part.isdecimal() else part for part in parts], path.name


def collect_photos(folder):
    extensions = {".jpg", ".jpeg", ".png"}
    photos = [p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in extensions]
    return sorted(photos, key=number_key)


def convert(folder, output, color=False):
    photos = collect_photos(folder)
    if not photos:
        raise ValueError(f"사진이 없습니다. {folder} 에 JPG, JPEG, PNG 파일을 넣어 주세요.")
    if output.suffix.lower() != ".pdf":
        raise ValueError("저장할 파일 이름은 .pdf로 끝나야 합니다.")
    if output.exists():
        raise ValueError(f"{output.name} 파일이 이미 있습니다. -o 새이름.pdf 로 저장하세요.")

    pages = []
    try:
        for path in photos:
            try:
                with Image.open(path) as image:
                    fixed = enhance(image, color)
                    pages.append(build_page(fixed))
                    fixed.close()
            except (OSError, ValueError, Image.DecompressionBombError):
                print(f"건너뜀: {path.name} (사진을 읽을 수 없습니다)")
                continue
            print(f"{len(pages)}쪽: {path.name}")
        if not pages:
            raise ValueError("열 수 있는 사진이 없습니다. 파일을 확인해 주세요.")
        save_pdf(pages, output)
        return len(pages)
    finally:
        for page in pages:
            page.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", type=Path, default=ROOT / "photos",
                        help="사진 폴더 (기본값: 프로그램 옆의 photos)")
    parser.add_argument("-o", "--output", type=Path, default=ROOT / "notes.pdf",
                        help="새 PDF 파일 경로 (기본값: notes.pdf)")
    parser.add_argument("--color", action="store_true", help="형광펜 등 원래 색상 유지")
    args = parser.parse_args()
    try:
        if args.folder == ROOT / "photos":
            args.folder.mkdir(exist_ok=True)
        if not args.folder.is_dir():
            raise ValueError(f"사진 폴더를 찾을 수 없습니다: {args.folder}")
        count = convert(args.folder, args.output, args.color)
    except (OSError, ValueError) as error:
        parser.exit(1, f"확인 필요: {error}\n")
    print(f"저장 완료: {args.output.resolve()} ({count}쪽)")


if __name__ == "__main__":
    main()
