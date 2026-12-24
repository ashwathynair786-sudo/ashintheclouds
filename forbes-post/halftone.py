# Newsprint treatment of the portrait -> vikas-halftone.png (tone only; the face is not altered)
from PIL import Image,ImageOps
import numpy as np
im=Image.open("vikas.webp").convert("L");print(im.size)
k=im.width/762
im=im.crop(tuple(int(v*k) for v in (72,10,682,904))).resize((820,1202),Image.LANCZOS)
g=np.asarray(ImageOps.autocontrast(im,cutoff=.5))/255.; g=np.clip(g*1.04+.03,0,1)**.8
y,x=np.mgrid[:g.shape[0],:g.shape[1]];w=2*np.pi/5.6/2**.5
s=(np.cos((x+y)*w)+np.cos((x-y)*w))/4+.5
dots=np.clip((s-g)*3+.5,0,1); a=.5*dots+.5*(1-g)
o=np.zeros(g.shape+(4,),np.uint8);o[...,:3]=(28,25,24);o[...,3]=np.clip(a,0,1)*245
Image.fromarray(o).save("vikas-halftone.png")
