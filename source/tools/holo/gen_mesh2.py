import numpy as np, base64, random
from PIL import Image, ImageFilter
c=Image.open('crop2.png').convert('RGB');W0,H0=c.size;a=np.asarray(c).astype(float);L=a.mean(2);M=Image.open('mask3.png').convert('L')
g=c.convert('L'); A=np.asarray(g).astype(float)/255
def blur(r): return np.asarray(g.filter(ImageFilter.GaussianBlur(r))).astype(float)/255
Lb=blur(14)
T=np.clip(0.55*A+0.5+1.6*(A-Lb)-0.25,0,1); T=np.clip((T-0.18)/0.75,0,1)**1.3
gb=blur(1.2);gx=np.gradient(gb,axis=1);gy=np.gradient(gb,axis=0);E=np.clip(np.hypot(gx,gy)*12,0,1)
mk=np.asarray(M.filter(ImageFilter.GaussianBlur(2))).astype(float)/255
b=np.asarray(M.filter(ImageFilter.GaussianBlur(42))).astype(float)/255
yy,xx=np.mgrid[0:H0,0:W0]
bust=np.clip(b*1.4-0.22,0,1)**0.75
bump=np.exp(-(((xx-440)/150)**2+((yy-400)/200)**2))
rel=np.clip(0.9*(blur(4)-blur(22))+0.35*(blur(12)-blur(45)),-0.09,0.09)
nose=np.exp(-(((xx-440)/30)**2+((yy-415)/70)**2))*0.10
depth=np.clip(0.50*bust+0.34*bump+nose+rel+0.06,0,1)
depth=depth*(0.55+0.45*np.clip(1.25-yy/H0,0,1))
depth=np.asarray(Image.fromarray((np.clip(depth,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.6))).astype(float)/255
step=5.2
xs=np.arange(8,W0-8,step); ys=np.arange(8,H0-8,step)
GW,GH=len(xs),len(ys)
Z=np.zeros((GH,GW),np.uint8);TT=np.zeros((GH,GW),np.uint8);EE=np.zeros((GH,GW),np.uint8);MM=np.zeros((GH,GW),np.uint8)
for j,y in enumerate(ys):
    for i,x in enumerate(xs):
        xi,yi=int(x),int(y)
        if mk[yi,xi]>0.5:
            MM[j,i]=1;Z[j,i]=int(np.clip(depth[yi,xi]*255,0,255));TT[j,i]=int(T[yi,xi]*255);EE[j,i]=int(E[yi,xi]*255)
print(GW,GH,int(MM.sum()))
b64=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
open('mesh_data.js','w').write('const GW=%d,GH=%d,SW=%d,SH=%d,ST=%.3f,X0=8,Y0=8;const DZ="%s",DT="%s",DE="%s",DM="%s";'%(GW,GH,W0,H0,step,b64(Z),b64(TT),b64(EE),b64(MM)))

# smooth silhouette polyline (top part), ordered by angle around centroid
mm=np.asarray(M.filter(ImageFilter.GaussianBlur(5))).astype(float)/255>0.5
er=np.asarray(Image.fromarray((mm*255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)))>0
bd=mm&~er
py_,px_=np.nonzero(bd)
keep=py_<H0*0.93
py_,px_=py_[keep],px_[keep]
cxm,cym=W0/2,H0*0.62
ang=np.arctan2(py_-cym,px_-cxm)
o=np.argsort(ang);px_,py_=px_[o].astype(float),py_[o].astype(float)
k=9
def sm(a):
    p=np.pad(a,(k,k),mode='edge');return np.convolve(p,np.ones(2*k+1)/(2*k+1),mode='valid')
px_,py_=sm(px_),sm(py_)
idx=np.arange(0,len(px_),3);px_,py_=px_[idx],py_[idx]
# keep only points that form a continuous run (break where jump is large)
zo=np.array([int(np.clip(depth[int(y),int(x)]*255,0,255)) for x,y in zip(px_,py_)],np.uint8)
brk=np.hypot(np.diff(px_),np.diff(py_))>48
b64u=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
open('mesh_data.js','a').write('const OL_N=%d,OLX="%s",OLY="%s",OLZ="%s",OLB="%s";'%(len(px_),b64u(np.round(px_*10).astype('<u2')),b64u(np.round(py_*10).astype('<u2')),b64u(zo),b64u(np.append(brk,False).astype(np.uint8))))
print('outline',len(px_))
