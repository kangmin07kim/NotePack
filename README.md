# NotePack

휴대폰으로 찍은 필기 사진을 파일명에 적힌 번호 순으로 모아 한 권의 PDF로 만드는 Python 프로그램입니다. 사진 속 글자를 인식하지 않고 사진 한 장을 한 페이지에 담습니다. 사진은 내 컴퓨터에서 처리합니다.

## 실행 예시

같은 필기를 기본 설정과 `--color`로 각각 변환한 결과입니다. 첫 번째 예제는 방향 정보가 들어 있는 사진이고, 두 번째는 가로 사진입니다.

| 기본 · 흑백 보정 | 컬러 유지 |
| :---: | :---: |
| ![목록 예제 흑백](docs/gray-1.png) | ![목록 예제 컬러](docs/color-1.png) |
| ![반복문 예제 흑백](docs/gray-2.png) | ![반복문 예제 컬러](docs/color-2.png) |

## 설치

Python 3.12를 권장합니다. 외부 패키지는 Pillow 하나입니다. 아래 명령은 이 저장소의 최상위 폴더에서 실행하세요.

```bash
python -m pip install -r requirements.txt
```

검증 환경: Linux, Python 3.12.16, Pillow 13.0.0. 설치 조건은 Pillow 11.0 이상입니다. Windows에서 `python` 대신 `py`를 쓰는 환경이라면 아래 명령도 같은 방식으로 바꿉니다.

## 사진 두 장으로 시작하기

```bash
python sample.py
python main.py
python main.py --color -o color.pdf
```

`sample.py`는 `photos` 폴더에 실습용 사진 2장을 만듭니다. 같은 이름의 기존 사진은 건드리지 않습니다. 비어 있던 폴더라면 기본 출력인 `notes.pdf`와 컬러 출력인 `color.pdf`에 각각 Lists, Loops 순으로 두 쪽이 들어갑니다.

## 내 사진 묶기

별도 폴더에 JPG, JPEG, PNG를 담고 아래 예시처럼 실행합니다. 폴더 이름에 공백이 있으면 따옴표로 묶습니다.

```bash
python main.py "내 필기" -o lecture.pdf
```

- 폴더를 지정하지 않으면 프로그램 옆의 `photos`를 사용합니다. 예제와 내 사진이 섞이지 않도록 확인하세요.
- 파일명 속 숫자를 기준으로 `1.jpg → 2.jpg → 10.jpg` 순으로 정렬합니다. 하위 폴더는 제외합니다.
- 사진의 방향 정보(EXIF)를 반영하고 투명한 부분은 흰색으로 채웁니다. 기본값은 흑백과 자동 명암 조절입니다. 형광펜 색을 남기려면 `--color`를 추가하세요.
- A4 세로 비율(1240 × 1754 px, 약 150 dpi)에 맞춰 원본 비율을 유지합니다. 가로 사진은 위아래 여백이 넓어집니다.
- 읽을 수 없는 사진은 건너뛰며, 입력이 비었거나 출력 파일이 존재하면 이유를 안내합니다. 다시 실행할 때는 `-o`로 새 이름을 지정하세요.
- Windows에서는 설치를 마친 뒤 사진 폴더를 `run.bat` 위에 끌어 놓아도 됩니다.
- 변환할 페이지를 메모리에 보관합니다. 사진이 아주 많다면 여러 폴더로 나누어 실행하세요.

## 구성과 확인

| 구분 | 파일 | 확인 명령 |
| --- | --- | --- |
| A · 사진 검색, 자연 정렬, 실행 | `main.py` | `python check.py A` |
| B · 방향, 배경, 명암 보정 | `enhance.py` | `python check.py B` |
| C · A4 배치, 여러 쪽 저장 | `export_pdf.py` | `python check.py C` |

`python check.py all`은 임시 폴더와 예제 이미지를 사용해 세 기능을 확인합니다. 정상이라면 PASS A, PASS B, PASS C가 차례로 표시됩니다.

## 참고 자료와 개발 도구

- 수업 자료: 구자경 교수, 오픈소스 SW 텀 프로젝트 안내 영상. 주제 및 협업·제출 요건을 참고했습니다.
- [Pillow ImageOps](https://pillow.readthedocs.io/en/stable/reference/ImageOps.html) — exif_transpose, grayscale, autocontrast, contain 함수 참고.
- [Pillow PDF 저장 형식](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#pdf) — 여러 장 저장과 해상도 옵션 참고.
- OpenAI ChatGPT/Codex를 주제 선정, 코드 작성, 예제 생성, 실행 검사와 문서 작성에 활용했습니다. 예제 이미지는 sample.py가 직접 그리며 외부 사진을 사용하지 않습니다.

## 라이선스

[MIT License](LICENSE)
