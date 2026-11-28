"""Zero-dependency sRGB <-> OKLab perceptual color distance helpers.

Reference math used by Play Color by Number (https://playcolorbynumber.com/)
for perceptual palette matching in client-side photo-to-color-by-number quantization.
"""

import math
from typing import Sequence, Tuple


def _srgb_channel_to_linear(c: float) -> float:
    c /= 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def srgb_to_oklab(r: int, g: int, b: int) -> Tuple[float, float, float]:
    """Convert 8-bit sRGB (0..255) to Björn Ottosson's OKLab (L, a, b)."""
    rl = _srgb_channel_to_linear(r)
    gl = _srgb_channel_to_linear(g)
    bl = _srgb_channel_to_linear(b)

    l_ = math.cbrt(0.4122214708 * rl + 0.5363325363 * gl + 0.0514459929 * bl)
    m_ = math.cbrt(0.2119034982 * rl + 0.6806995451 * gl + 0.1073969566 * bl)
    s_ = math.cbrt(0.0883024619 * rl + 0.2817188376 * gl + 0.6299787005 * bl)

    L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    a = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    b_out = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
    return (L, a, b_out)


def oklab_dist_sq(c1: Tuple[float, float, float], c2: Tuple[float, float, float]) -> float:
    return (c1[0] - c2[0]) ** 2 + (c1[1] - c2[1]) ** 2 + (c1[2] - c2[2]) ** 2


def nearest_palette_index(rgb: Tuple[int, int, int], palette_rgb: Sequence[Tuple[int, int, int]]) -> int:
    """Return 1-based numbered pigment index closest in perceptual OKLab space."""
    target = srgb_to_oklab(*rgb)
    best_idx = 0
    best_d = float("inf")
    for idx, p in enumerate(palette_rgb):
        d = oklab_dist_sq(target, srgb_to_oklab(*p))
        if d < best_d:
            best_d = d
            best_idx = idx
    return best_idx + 1


if __name__ == "__main__":
    pine = (36, 91, 80)
    print("OKLab(#245B50):", tuple(round(x, 4) for x in srgb_to_oklab(*pine)))
