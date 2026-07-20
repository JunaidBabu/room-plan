"""
make_wood.py — tileable wood PBR maps: wood_albedo.png, wood_rough.png, wood_normal.png
Run: python3 textures/make_wood.py
"""
import os, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
N = 1024
rng = np.random.default_rng(21)

def tnoise(power):
    fx = np.fft.fftfreq(N)[:, None]; fy = np.fft.fftfreq(N)[None, :]
    f = np.sqrt(fx**2 + fy**2); f[0,0] = 1
    amp = 1/np.power(f, power); amp[0,0] = 0
    im = np.fft.ifft2(amp*np.exp(1j*rng.uniform(0,2*np.pi,(N,N)))).real
    im -= im.min(); im /= im.max(); return im

x = np.linspace(0,1,N,endpoint=False)[None,:].repeat(N,0)
warp = tnoise(2.8)                       # slow wander of the grain
fine = tnoise(3.6)                        # fine fibre detail
K = 22                                     # grain lines across the tile
grain = 0.5 + 0.5*np.sin(2*np.pi*(x*K + (warp-0.5)*2.2))
grain = grain**1.5                         # sharpen lines
grain = np.clip(grain*0.85 + fine*0.25, 0, 1)

# albedo: warm brown, darker along grain lines
dark = np.array([92,58,32],float); light = np.array([158,112,64],float)
alb = dark[None,None,:] + (light-dark)[None,None,:]*grain[...,None]
alb = np.clip(alb + (fine[...,None]-0.5)*10, 0, 255).astype(np.uint8)
Image.fromarray(alb).save(os.path.join(HERE,"wood_albedo.png"))

# roughness: grain grooves a touch rougher
rough = np.clip(0.5 + (1-grain)*0.18 + (fine-0.5)*0.05, 0, 1)
Image.fromarray((rough*255).astype(np.uint8)).save(os.path.join(HERE,"wood_rough.png"))

# normal from grain height
h = grain*0.6 + fine*0.4
gy, gx = np.gradient(h)
s = 3.0
nx = -gx*s; ny = -gy*s; nz = np.ones_like(h)
ln = np.sqrt(nx*nx+ny*ny+nz*nz)
nrm = np.stack([nx/ln, ny/ln, nz/ln], -1)*0.5+0.5
Image.fromarray((nrm*255).astype(np.uint8)).save(os.path.join(HERE,"wood_normal.png"))
print("WROTE wood_albedo/rough/normal")
