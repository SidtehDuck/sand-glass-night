"""Shared by tint and make_newtab. Wallpapers come from anywhere, and ImageMagick goes by what is inside a file: an SVG or a script of
its own, named .png, could make it open other files or addresses. So the first bytes decide, and it is told what to read."""
import pathlib


def read(path):
    """("png:-", the data) for ImageMagick's standard input. ValueError if it is no photo or drawing made of pixels."""
    data = pathlib.Path(path).read_bytes()
    for start, kind in ((b"\x89PNG\r\n\x1a\n", "png"), (b"\xff\xd8\xff", "jpeg"), (b"GIF8", "gif"), (b"BM", "bmp"), (b"II*\0", "tiff"), (b"MM\0*", "tiff"), (b"\xff\x0a", "jxl"), (b"\0\0\0\x0cJXL ", "jxl")):
        if data.startswith(start): return kind + ":-", data
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP": return "webp:-", data
    if data[4:8] == b"ftyp" and data[8:12] in (b"avif", b"avis"): return "avif:-", data
    if data[4:8] == b"ftyp" and data[8:12] in (b"heic", b"heix", b"mif1", b"msf1"): return "heic:-", data
    raise ValueError(f"{path} is not a PNG, JPEG, WebP, AVIF, HEIC, JPEG XL, TIFF, BMP or GIF")
