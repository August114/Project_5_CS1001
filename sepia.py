import sys

import data
import ppm_helpers


def sepia_pixel(pixel: data.Pixel, max_color: int) -> data.Pixel:
    """Compute a sepia-toned Pixel using the original RGB channels."""
    r, g, b = pixel.red, pixel.green, pixel.blue
    new_r = ppm_helpers.clamp_channel(0.393 * r + 0.769 * g + 0.189 * b, max_color)
    new_g = ppm_helpers.clamp_channel(0.349 * r + 0.686 * g + 0.168 * b, max_color)
    new_b = ppm_helpers.clamp_channel(0.272 * r + 0.534 * g + 0.131 * b, max_color)
    return data.Pixel(new_r, new_g, new_b)


def apply_sepia(image: data.Image) -> data.Image:
    """Return a new sepia-filtered copy of image."""
    return ppm_helpers.transform_pixels(
        image, lambda _r, _c, px, max_c: sepia_pixel(px, max_c)
    )


def main() -> None:
    """CLI entry point for sepia transformation."""
    if len(sys.argv) != 2:
        print("Error: usage: python sepia.py <input_image.ppm>")
        sys.exit(1)

    image = ppm_helpers.load_ppm_image(sys.argv[1])
    result = apply_sepia(image)
    ppm_helpers.write_ppm_image("sepia.ppm", result)


if __name__ == "__main__":
    main()
