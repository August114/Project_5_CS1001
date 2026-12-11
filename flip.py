import sys

import data
import ppm_helpers


def to_grid(image: data.Image) -> list[list[data.Pixel]]:
    """Convert an Image's flat row-major pixel list into a 2D [row][col] list."""
    width = image.header.width
    height = image.header.height
    return [image.pixels[r * width : (r + 1) * width] for r in range(height)]


def from_grid(grid: list[list[data.Pixel]], header: data.Header) -> data.Image:
    """Flatten a 2D [row][col] pixel grid back into a data.Image."""
    flat_pixels = [pixel for row in grid for pixel in row]
    return data.Image(data.Header(header.width, header.height, header.max_color), flat_pixels)


def flip_horizontal(image: data.Image) -> data.Image:
    """Return a new Image with columns reversed within each row."""
    grid = to_grid(image)
    flipped_grid = [list(reversed(row)) for row in grid]
    return from_grid(flipped_grid, image.header)


def flip_vertical(image: data.Image) -> data.Image:
    """Return a new Image with row order reversed."""
    grid = to_grid(image)
    flipped_grid = list(reversed(grid))
    return from_grid(flipped_grid, image.header)


def main() -> None:
    """CLI entry point for horizontal and vertical image flips."""
    if len(sys.argv) != 2:
        print("Error: usage: python flip.py <input_image.ppm>")
        sys.exit(1)

    image = ppm_helpers.load_ppm_image(sys.argv[1])
    ppm_helpers.write_ppm_image("flip_horizontal.ppm", flip_horizontal(image))
    ppm_helpers.write_ppm_image("flip_vertical.ppm", flip_vertical(image))


if __name__ == "__main__":
    main()
