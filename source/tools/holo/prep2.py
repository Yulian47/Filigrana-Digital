import numpy as np
from PIL import Image, ImageFilter
im=Image.open('/tmp/claude-0/-home-user/3aa9bc7d-0de5-5405-b04a-df87f45de255/images/102.webp').convert('RGB')
c=im.crop((30,362,920,1322)); c.save('crop2.png'); W0,H0=c.size
a=np.asarray(c).astype(float); L=a.mean(2)
bl=c.convert('L').filter(ImageFilter.GaussianBlur(1.8)); b=np.asarray(bl).astype(float)
gx=np.gradient(b,axis=1);gy=np.gradient(b,axis=0);g=np.hypot(gx,gy)
yy,xx=np.mgrid[0:H0,0:W0]
ell=(((xx-W0/2)/(W0/2-20))**2+((yy-H0/2)/(H0/2-20))**2)<1
m=(((g>2.6)|(L<75))&ell).astype(np.uint8)*255
M=Image.fromarray(m).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.MedianFilter(17))
M=M.filter(ImageFilter.MaxFilter(61)).filter(ImageFilter.MinFilter(61)).filter(ImageFilter.GaussianBlur(6)).point(lambda v:255 if v>110 else 0)
M.save('mask3.png'); print(W0,H0)
from PIL import ImageDraw
mm=M.copy().convert('L'); mm=mm.filter(ImageFilter.MedianFilter(9))
fl=mm.copy(); ImageDraw.floodfill(fl,(2,2),128)   # outside -> 128
arr=np.asarray(fl); filled=np.where(arr==128,0,255).astype(np.uint8)
Image.fromarray(filled).save('mask3.png')
