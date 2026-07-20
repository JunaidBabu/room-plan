"""make_fabric.py — fabric weave normal + roughness (grayscale; base color kept per-object)."""
import os, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); N = 512
rng = np.random.default_rng(9)
x = np.linspace(0,2*np.pi,N,endpoint=False)[None,:].repeat(N,0)
y = np.linspace(0,2*np.pi,N,endpoint=False)[:,None].repeat(N,1)
F = 64
weave = (np.sin(x*F)*0.5+0.5)*(np.cos(y*F)*0.0+1.0)*0.5 + (np.cos(y*F)*0.5+0.5)*0.5
fine = rng.random((N,N))
h = np.clip(weave*0.8 + fine*0.2, 0, 1)
gy,gx = np.gradient(h); s=1.5
nx=-gx*s; ny=-gy*s; nz=np.ones_like(h)
ln=np.sqrt(nx*nx+ny*ny+nz*nz)
nrm=np.stack([nx/ln,ny/ln,nz/ln],-1)*0.5+0.5
Image.fromarray((nrm*255).astype(np.uint8)).save(HERE+"/fabric_normal.png")
rough=np.clip(0.82+(fine-0.5)*0.12,0,1)
Image.fromarray((rough*255).astype(np.uint8)).save(HERE+"/fabric_rough.png")
print("WROTE fabric maps")
