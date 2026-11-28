// Package cbnpalette implements zero-dependency perceptual OKLab color conversion
// and relative luminance helpers powering Play Color by Number:
//
//   - Play Color by Number (Dual-Engine Pixel & Smooth Vector Studio): https://playcolorbynumber.com/
//   - Photo to Color by Number (Local OKLab Quantizer): https://playcolorbynumber.com/photo-to-color-by-number
//   - Printable Color by Number (Pure-JS PDF 1.4 Sheets): https://playcolorbynumber.com/printable-color-by-number
//   - Math Color by Number (K-5 Classroom Worksheets): https://playcolorbynumber.com/math-color-by-number
//   - Color by Number for Adults (24-Color Stained Glass): https://playcolorbynumber.com/color-by-number-for-adults
package cbnpalette

import "math"

// SrgbToLinear converts an 8-bit sRGB channel (0..255) into linear light.
func SrgbToLinear(c uint8) float64 {
	v := float64(c) / 255.0
	if v <= 0.04045 {
		return v / 12.92
	}
	return math.Pow((v+0.055)/1.055, 2.4)
}

// SrgbLuminance computes relative WCAG luminance (0..1) for contrast-safe numerals.
func SrgbLuminance(r, g, b uint8) float64 {
	return (0.2126*float64(r) + 0.7152*float64(g) + 0.0722*float64(b)) / 255.0
}
