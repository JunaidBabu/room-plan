"""make_tile.py — tileable ceramic-tile PBR: tile_albedo/rough/normal.png"""
import os, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); N = 1024
rng = np.random.default_rng(5)
TILES = 4; GROUT = 0.022

ix = np.linspace(0,1,N,endpoint=False)[None,:].repeat(N,0)
iy = np.linspace(0,1,N,endpoint=False)[:,None].repeat(N,1)
u = (ix*TILES) % 1; v = (iy*TILES) % 1
edge = np.minimum(np.minimum(u,1-u), np.minimum(v,1-v))
grout = (edge < GROUT).astype(float)
soft = np.clip((edge-GROUT)/0.02, 0, 1)          # soft grout edge

# per-tile subtle brightness variation
tid = (np.floor(ix*TILES) + np.floor(iy*TILES)*TILES).astype(int)
var = (rng.random(TILES*TILES)[tid % (TILES*TILES)] - 0.5) * 14

tile_col = np.array([228,226,220],float)          # warm off-white ceramic
grout_col = np.array([150,148,143],float)
alb = tile_col[None,None,:] + var[...,None]
alb = alb*soft[...,None] + grout_col[None,None,:]*(1-soft[...,None])
alb = np.clip(alb,0,255).astype(np.uint8)
Image.fromarray(alb).save(HERE+"/tile_albedo.png")

# roughness: glossy tile, matte grout
rough = np.clip(0.15 + (1-soft)*0.5, 0, 1)
Image.fromarray((rough*255).astype(np.uint8)).save(HERE+"/tile_rough.png")

# normal: grout lines recessed
h = soft
gy,gx = np.gradient(h); s=4.0
nx=-gx*s; ny=-gy*s; nz=np.ones_like(h)
ln=np.sqrt(nx*nx+ny*ny+nz*nz)
nrm=np.stack([nx/ln,ny/ln,nz/ln],-1)*0.5+0.5
Image.fromarray((nrm*255).astype(np.uint8)).save(HERE+"/tile_normal.png")
print("WROTE tile maps")
