# NotePack

필기 사진을 파일명에 적힌 번호 순으로 정리하고, 여러 쪽의 PDF로 묶는 파이썬 프로그램입니다.

## 실행
Python 3.12 권장, 외부 라이브러리는 Pillow 11.0 이상입니다.
```bash
python -m pip install -r requirements.txt
python sample.py
python main.py
python main.py --color -o color.pdf
```

직접 찍은 사진은 photos 폴더 또는 직접 지정한 별도 폴더에 넣습니다. 같은 이름의 PDF는 덮어쓰지 않습니다.

## 기능별 작업
- A : main.py로 JPG, JPEG, PNG를 자연 정렬하고 PDF로 저장합니다. `python check.py A`
- B : enhance.py에 EXIF 회전, PNG 배경과 흑백 명암 보정을 적용합니다. `python check.py B`
- C : export_pdf.py에 A4 비율 중앙 배치와 안전한 저장을 적용합니다. `python check.py C`

보정과 배치를 각각 통합하기 전에는 B, C 검사가 통과하지 않을 수 있습니다. 병합한 뒤 `python check.py all`로 함께 확인합니다.

## 예제 · 완성 버전의 출력 목표
![출력 예제](docs/gray-1.png)

## 참고
오픈소스 SW 텀 프로젝트 안내, Python Pillow(ImageOps 및 PDF 저장), ChatGPT/Codex(기획, 구현, 검사, 문서 작성).
