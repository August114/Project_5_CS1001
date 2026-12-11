import math
import sys

import data
import ppm_helpers


def parse_fade_args(argv: list[str]) -> tuple[str, int, int, int]:
    """Validate and parse CLI arguments: <path> <center_row> <center_col> <radius>."""
    if len(argv) != 5:
        raise ValueError("Usage: python fade.py <input_image.ppm> <center_row> <center_col> <radius>")

    filepath = argv[1]
    try:
        center_row = int(argv[2])
        center_col = int(argv[3])
        radius = int(argv[4])
    except ValueError as exc:
        raise ValueError("Center row, center column, and radius must be integers.") from exc

    if radius <= 0:
        raise ValueError("Radius must be a positive integer greater than 0.")

    return filepath, center_row, center_col, radius


def fade_scale(row: int, col: int, center_row: int, center_col: int, radius: int) -> float:
    """Compute the fade brightness multiplier at (row, col), floored at 0.2."""
    distance = math.hypot(row - center_row, col - center_col)
    return max(0.2, (radius - distance) / radius)


def fade_pixel(
    row: int,
    col: int,
    pixel: data.Pixel,
    max_color: int,
    center_row: int,
    center_col: int,
    radius: int,
) -> data.Pixel:
    """Scale a pixel's RGB values according to its distance from (center_row, center_col)."""
    scale = fade_scale(row, col, center_row, center_col, radius)
    new_r = ppm_helpers.clamp_channel(pixel.red * scale, max_color)
    new_g = ppm_helpers.clamp_channel(pixel.green * scale, max_color)
    new_b = ppm_helpers.clamp_channel(pixel.blue * scale, max_color)
    return data.Pixel(new_r, new_g, new_b)


def apply_fade(
    image: data.Image, center_row: int, center_col: int, radius: int
) -> data.Image:
    """Return a new faded copy of image centered at (center_row, center_col)."""
    return ppm_helpers.transform_pixels(
        image,
        lambda r, c, px, max_c: fade_pixel(r, c, px, max_c, center_row, center_col, radius),
    )


def main() -> None:
    """CLI entry point for radial fade transformation."""
    try:
        filepath, center_row, center_col, radius = parse_fade_args(sys.argv)
    except ValueError as exc:
        print(f"Error: {exc}")
        sys.exit(1)

    image = ppm_helpers.load_ppm_image(filepath)
    result = apply_fade(image, center_row, center_col, radius)
    ppm_helpers.write_ppm_image("faded.ppm", result)


if __name__ == "__main__":
    main()
