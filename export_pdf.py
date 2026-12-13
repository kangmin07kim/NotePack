"""사진을 원래 크기로 차례대로 PDF에 저장합니다."""


def build_page(image):
    return image.copy()


def save_pdf(pages, output):
    with open(output, "xb") as stream:
        pages[0].save(stream, "PDF", resolution=150, save_all=True,
                      append_images=pages[1:], quality=92, title="NotePack")
