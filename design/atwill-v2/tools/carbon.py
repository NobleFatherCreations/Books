"""Build-time: a tileable carbon-paper overlay for the dark sheets (art/carbon-d.webp).
Waxy sheen (low-frequency blotches), fine fibre, and faint rubbed marks where a page above was written on.
White on transparent, low alpha: the sheet colour shows through, so the theme tokens still decide the colour."""
import numpy as np
from PIL import Image
from pathlib import Path
N, rng = 256, np.random.default_rng(7)
def band(lo, hi, stretch=1.0):  # tileable band-limited noise via FFT; stretch > 1 drags it sideways like a rubbed carbon
    f = (np.fft.fftfreq(N)[:, None]) ** 2 + (np.fft.fftfreq(N)[None, :] * stretch) ** 2
    m = ((f >= lo ** 2) & (f <= hi ** 2)).astype(float)
    x = np.real(np.fft.ifft2(np.fft.fft2(rng.standard_normal((N, N))) * m))
    return (x - x.min()) / (np.ptp(x) + 1e-9)
sheen = np.clip(band(0.002, 0.03, 7) * 1.7 - .6, 0, 1)   # long horizontal wax streaks          # wax catching the light in broad patches
fibre = band(0.12, 0.5, 3)                                          # paper tooth
# rubbed marks: short horizontal strokes, the ghost of handwriting pressed through from the top copy
rub = np.zeros((N, N))
for _ in range(22):
    y, x0, L = rng.integers(0, N), rng.integers(0, N), rng.integers(30, 120)
    for i in range(L):
        yy = (y + int(3 * np.sin(i / 9 + x0))) % N
        rub[yy % N, (x0 + i) % N] = 1; rub[(yy + 1) % N, (x0 + i) % N] = .6
k = np.fft.fft2(rub) * np.exp(-(np.fft.fftfreq(N)[:, None] ** 2 + np.fft.fftfreq(N)[None, :] ** 2) / (2 * .06 ** 2))
rub = np.real(np.fft.ifft2(k)); rub = rub / rub.max()
a = np.clip(sheen * .07 + (fibre - .5) * .05 + rub * .05, 0, 1)
img = np.zeros((N, N, 4), np.uint8); img[..., :3] = 255; img[..., 3] = (a * 255).astype(np.uint8)
out = Path(__file__).parent.parent / "art" / "carbon-d.webp"
Image.fromarray(img, "RGBA").save(out, "WEBP", quality=55, method=6)
print(out, out.stat().st_size)
