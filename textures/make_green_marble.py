"""
make_green_marble.py — generate a seamless, tileable green marble texture.

Output: textures/green_marble.png

Approach: build tileable fractal noise (periodic via inverse FFT), domain-warp it,
then take ridge lines (|2n-1| troughs) to get a natural *branching* vein network —
not a regular grid. Warp fields are themselves periodic, so tiling is preserved.

Run:  python3 textures/make_green_marble.py
"""
import os
import numpy as np
from PIL import Image

N = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "green_marble.png")
rng = np.random.default_rng(11)

def tileable_noise(n, power):
    """Periodic fractal noise in [0,1] via inverse FFT of a 1/f^power spectrum."""
    fx = np.fft.fftfreq(n)[:, None]
    fy = np.fft.fftfreq(n)[None, :]
    f = np.sqrt(fx**2 + fy**2)
    f[0, 0] = 1.0
    amp = 1.0 / np.power(f, power)
    amp[0, 0] = 0.0
    img = np.fft.ifft2(amp * np.exp(1j * rng.uniform(0, 2*np.pi, (n, n)))).real
    img -= img.min(); img /= img.max()
    return img

def sample(field, xi, yi):
    """Periodic bilinear sample of `field` at fractional coords xi,yi in tile units."""
    fx = (xi % 1.0) * N; fy = (yi % 1.0) * N
    x0 = np.floor(fx).astype(int) % N; y0 = np.floor(fy).astype(int) % N
    x1 = (x0 + 1) % N;   y1 = (y0 + 1) % N
    dx = fx - np.floor(fx); dy = fy - np.floor(fy)
    v0 = field[y0, x0] * (1-dx) + field[y0, x1] * dx
    v1 = field[y1, x0] * (1-dx) + field[y1, x1] * dx
    return v0 * (1-dy) + v1 * dy

x = np.linspace(0, 1, N, endpoint=False)[None, :].repeat(N, 0)
y = np.linspace(0, 1, N, endpoint=False)[:, None].repeat(N, 1)

# domain-warp fields (periodic)
wx = tileable_noise(N, 3.0) - 0.5
wy = tileable_noise(N, 3.0) - 0.5

# primary branching vein network
base1 = tileable_noise(N, 2.2)
w1 = sample(base1, x + 0.18*wx, y + 0.18*wy)
veins1 = np.clip(1.0 - np.abs(2.0*w1 - 1.0), 0, 1) ** 2.5

# finer secondary veins, warped differently
base2 = tileable_noise(N, 2.7)
w2 = sample(base2, x + 0.12*wy, y - 0.12*wx)
veins2 = np.clip(1.0 - np.abs(2.0*w2 - 1.0), 0, 1) ** 5.0

vein_mask = np.clip(veins1 * 0.95 + veins2 * 0.5, 0, 1)

# gentle green mottling in the base
mottle = tileable_noise(N, 2.4)

dark  = np.array([6, 30, 19], float)      # deep green (darker)
light = np.array([16, 56, 37], float)     # slightly lighter green
vein  = np.array([200, 226, 208], float)  # pale veining

base = dark[None, None, :] + (light - dark)[None, None, :] * mottle[..., None]
color = base + (vein[None, None, :] - base) * vein_mask[..., None]
color = np.clip(color, 0, 255).astype(np.uint8)

Image.fromarray(color).save(OUT)
print("WROTE:", OUT)
