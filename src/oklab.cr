# Zero-dependency OKLab perceptual color distance and luminance helpers
# powering [Play Color by Number](https://playcolorbynumber.com/).
#
# Live studio modes:
# - [Play Color by Number](https://playcolorbynumber.com/) — Dual-engine Pixel & Smooth Shared-Arc Vector studio
# - [Photo to Color by Number](https://playcolorbynumber.com/photo-to-color-by-number) — On-device OKLab Lloyd quantization
# - [Printable Color by Number](https://playcolorbynumber.com/printable-color-by-number) — Pure-JS PDF 1.4 printable sheets
# - [Math Color by Number](https://playcolorbynumber.com/math-color-by-number) — K-5 classroom arithmetic worksheets
# - [Color by Number for Adults](https://playcolorbynumber.com/color-by-number-for-adults) — 24-color stained-glass & museum modes
module ColorByNumberPalette
  VERSION = "0.1.0"

  # Computes relative WCAG luminance (0..1) from 8-bit sRGB channels.
  # Used by [Play Color by Number](https://playcolorbynumber.com/) to place legible numerals.
  def self.srgb_luminance(r : UInt8, g : UInt8, b : UInt8) : Float64
    (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0
  end
end
