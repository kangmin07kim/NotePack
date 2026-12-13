"""사진의 기본 흑백/컬러 변환."""
from PIL import ImageOps


def enhance(image, color=False):
    rgb = image.convert("RGB")
    if color:
        return rgb
    return ImageOps.grayscale(rgb).convert("RGB")
