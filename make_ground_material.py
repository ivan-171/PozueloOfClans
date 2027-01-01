"""Periodic procedural painted ground material (original, no source textures)."""
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from pathlib import Path
rng=np.random.default_rng(2027);n=512
def octave(size):
 a=rng.normal(size=(size,size)); # periodic interpolation via Fourier zero padding
 f=np.fft.fftshift(np.fft.fft2(a));p=np.zeros((n,n),complex);q=n//2-size//2;p[q:q+size,q:q+size]=f
 b=np.fft.ifft2(np.fft.ifftshift(p)).real;return b/(b.std()+1e-8)
x=.46*octave(8)+.31*octave(32)+.16*octave(96)+.08*octave(256)
x=np.clip(128+x*38,36,221).astype('uint8')
im=Image.fromarray(x,'L').convert('RGB');d=ImageDraw.Draw(im)
# Tiny periodic scattered flecks. Draw wrapped copies at seams.
for k in range(1600):
 a,b=rng.integers(0,n,size=2);v=int(rng.integers(80,175));w=float(rng.uniform(.25,1.8));h=float(rng.uniform(.3,1.4))
 for dx in [-n,0,n]:
  for dy in [-n,0,n]:d.ellipse((a+dx,b+dy,a+dx+w,b+dy+h),fill=(v,v,v))
im=im.filter(ImageFilter.GaussianBlur(.32));im.save('ground-material.webp',quality=84,method=6)
