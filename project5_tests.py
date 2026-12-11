import unittest

import data
import fade
import flip
import ppm_helpers
import sepia


def make_image(
    width: int, height: int, max_color: int, rgb_list: list[tuple[int, int, int]]
) -> data.Image:
    pixels = [data.Pixel(r, g, b) for r, g, b in rgb_list]
    return data.Image(data.Header(width, height, max_color), pixels)


class TestProject5(unittest.TestCase):
    # ppm_helpers tests
    def test_clamp_channel_truncation_and_bounds(self) -> None:
        self.assertEqual(ppm_helpers.clamp_channel(127.9, 255), 127)
        self.assertEqual(ppm_helpers.clamp_channel(300.4, 255), 255)
        self.assertEqual(ppm_helpers.clamp_channel(-5.2, 255), 0)

    def test_transform_pixels_preserves_dimensions(self) -> None:
        img = make_image(2, 1, 255, [(10, 20, 30), (40, 50, 60)])
        out = ppm_helpers.transform_pixels(
            img, lambda _r, _c, px, _m: data.Pixel(px.red + 1, px.green, px.blue)
        )
        self.assertEqual((out.header.width, out.header.height), (2, 1))
        self.assertEqual(out.pixels[0].red, 11)
        self.assertEqual(img.pixels[0].red, 10)

    # sepia tests
    def test_sepia_pixel_truncation_and_cap(self) -> None:
        white_sepia = sepia.sepia_pixel(data.Pixel(255, 255, 255), 255)
        self.assertEqual(
            (white_sepia.red, white_sepia.green, white_sepia.blue), (255, 255, 238)
        )

        gray_sepia = sepia.sepia_pixel(data.Pixel(100, 100, 100), 255)
        self.assertEqual(
            (gray_sepia.red, gray_sepia.green, gray_sepia.blue), (135, 120, 93)
        )

    def test_apply_sepia_image(self) -> None:
        img = make_image(1, 2, 255, [(0, 0, 0), (100, 100, 100)])
        out = sepia.apply_sepia(img)
        self.assertEqual(
            (out.pixels[0].red, out.pixels[0].green, out.pixels[0].blue), (0, 0, 0)
        )
        self.assertEqual(
            (out.pixels[1].red, out.pixels[1].green, out.pixels[1].blue), (135, 120, 93)
        )

    # fade tests
    def test_parse_fade_args_valid_and_invalid(self) -> None:
        self.assertEqual(
            fade.parse_fade_args(["fade.py", "a.ppm", "-5", "10", "20"]),
            ("a.ppm", -5, 10, 20),
        )
        with self.assertRaises(ValueError):
            fade.parse_fade_args(["fade.py", "a.ppm", "1", "2", "0"])
        with self.assertRaises(ValueError):
            fade.parse_fade_args(["fade.py", "a.ppm", "abc", "2", "10"])

    def test_fade_scale_center_and_minimum_floor(self) -> None:
        self.assertAlmostEqual(fade.fade_scale(5, 5, 5, 5, 10), 1.0)
        self.assertAlmostEqual(fade.fade_scale(100, 100, 0, 0, 10), 0.2)

    # flip tests (nonsquare 3x2 image)
    def test_flip_horizontal_nonsquare(self) -> None:
        img = make_image(
            3, 2, 255, [(1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0), (5, 0, 0), (6, 0, 0)]
        )
        h = flip.flip_horizontal(img)
        self.assertEqual([p.red for p in h.pixels], [3, 2, 1, 6, 5, 4])

    def test_flip_vertical_nonsquare(self) -> None:
        img = make_image(
            3, 2, 255, [(1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0), (5, 0, 0), (6, 0, 0)]
        )
        v = flip.flip_vertical(img)
        self.assertEqual([p.red for p in v.pixels], [4, 5, 6, 1, 2, 3])


if __name__ == "__main__":
    unittest.main()
