# Color by Number Palette & Shared-Arc Reference Toolkit

Lightweight, zero-dependency reference utilities for perceptual **OKLab color quantization**, **TopoJSON-style shared-arc region extraction**, and **WinAnsi-safe classroom math sheet encoding** powering [Play Color by Number](https://playcolorbynumber.com/).

## Live Studio Modes

- **[Play Color by Number Studio](https://playcolorbynumber.com/)** — 100% browser-local dual-engine (Pixel Grid + Smooth Shared-Arc Vector) color-by-number studio with 66 curated legal-provenance puzzles (stained glass, museum works, pixel sprites, and math sheets), zero uploads, and zero ads.
- **[Photo to Color by Number](https://playcolorbynumber.com/photo-to-color-by-number)** — Client-side OKLab Lloyd quantization that converts any local photo into a playable or printable numbered template entirely inside IndexedDB.
- **[Color by Number for Adults](https://playcolorbynumber.com/color-by-number-for-adults)** — High-detail 24-color stained-glass mandalas and museum paintings with Dark Comfort canvas mode.
- **[Printable Color by Number](https://playcolorbynumber.com/printable-color-by-number)** — Pure-JS PDF 1.4 vector sheet generator with colorblind-friendly pigment names, full-color answer keys, and 2×2 poster tiling.
- **[Math Color by Number](https://playcolorbynumber.com/math-color-by-number)** — Seeded K–5 classroom worksheet generator (`+`, `−`, `×`, `÷`) with large `5×5` printable cells and Chromebook keyboard entry.
- **[Pixel Color by Number](https://playcolorbynumber.com/pixel-color-by-number)** — Crisp pixel-grid coloring backed by MIT & CC0 sprite assets.

## Reference Implementation (`oklab_quant.py` & `index.html`)

```python
from oklab_quant import srgb_to_oklab, nearest_palette_index

lab = srgb_to_oklab(36, 91, 80)  # Deep Pine (#245B50)
```

## Sister Client-Side Web Utilities & Games

Part of the zero-upload web engineering lab alongside [Offline GIF Editor](https://offlinegifeditor.com/), [Audio Visualizer Online](https://audiovisualizeronline.com/), [Get Word Ladder](https://getwordladder.com/), [Play Size Comparison](https://playsizecomparison.com/), [Guess The Animal Game](https://guesstheanimalgame.com/), [PuzzleFern](https://puzzlefern.com/), and [MakeMeRap](https://makemerap.com/).

## License

MIT © 2026 Rocky Yang (`rockyyang`)
