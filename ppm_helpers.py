import sys
from typing import Callable

import data
import utility


def clamp_channel(value: float, max_color: int) -> int:
    """Truncate a floating-point channel value to int and clamp to [0, max_color]."""
    truncated = int(value)
    if truncated < 0:
        return 0
    if truncated > max_color:
        return max_color
    return truncated


def load_ppm_image(filepath: str) -> data.Image:
    """Open and parse a P3 PPM image using utility.get_image, exiting cleanly on error."""
    try:
        with open(filepath, "r", encoding="utf-8") as infile:
            return utility.get_image(infile)
    except OSError as exc:
        print(f"Error: could not open image file '{filepath}': {exc}")
        sys.exit(1)
    except Exception as exc:
        print(f"Error: invalid PPM image format in '{filepath}': {exc}")
        sys.exit(1)


def write_ppm_image(filepath: str, image: data.Image) -> None:
    """Write a data.Image object to a plain-text P3 PPM file."""
    header = image.header
    try:
        with open(filepath, "w", encoding="utf-8") as outfile:
            outfile.write("P3\n")
            outfile.write(f"{header.width} {header.height}\n")
            outfile.write(f"{header.max_color}\n")
            for pixel in image.pixels:
                outfile.write(f"{pixel.red} {pixel.green} {pixel.blue}\n")
    except OSError as exc:
        print(f"Error: could not write output image '{filepath}': {exc}")
        sys.exit(1)


def transform_pixels(
    image: data.Image, pixel_fn: Callable[[int, int, data.Pixel, int], data.Pixel]
) -> data.Image:
    """Return a new data.Image by applying pixel_fn(row, col, pixel, max_color) to each pixel."""
    width = image.header.width
    height = image.header.height
    max_color = image.header.max_color
    new_pixels: list[data.Pixel] = []

    for idx, pixel in enumerate(image.pixels):
        row = idx // width
        col = idx % width
        new_pixels.append(pixel_fn(row, col, pixel, max_color))

    new_header = data.Header(width, height, max_color)
    return data.Image(new_header, new_pixels)
