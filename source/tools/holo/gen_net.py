import numpy as np, base64, random
from PIL import Image, ImageFilter
random.seed(21); np.random.seed(21)
c=Image.open('crop2.png').convert('RGB');W0,H0=c.size;a=np.asarray(c).astype(float)
M=Image.open('mask3.png').convert('L')
g=c.convert('L'); A=np.asarray(g).astype(float)/255
def blur(r): return np.asarray(g.filter(ImageFilter.GaussianBlur(r))).astype(float)/255
Lb=blur(14); T=np.clip(0.50*A+0.5+2.2*(A-Lb)-0.28,0,1); T=np.clip((T-0.2)/0.72,0,1)**1.2
gb=blur(1.4);gx=np.gradient(gb,axis=1);gy=np.gradient(gb,axis=0);E=np.clip(np.hypot(gx,gy)*11,0,1)
mk=np.asarray(M.filter(ImageFilter.GaussianBlur(2))).astype(float)/255>0.5
b=np.asarray(M.filter(ImageFilter.GaussianBlur(42))).astype(float)/255
yy,xx=np.mgrid[0:H0,0:W0]
bust=np.clip(b*1.4-0.22,0,1)**0.75
bump=np.exp(-(((xx-440)/150)**2+((yy-400)/200)**2)); nose=np.exp(-(((xx-440)/30)**2+((yy-415)/70)**2))*0.10
rel=np.clip(0.9*(blur(4)-blur(22))+0.35*(blur(12)-blur(45)),-0.09,0.09)
depth=np.clip(0.50*bust+0.34*bump+nose+rel+0.06,0,1)*(0.55+0.45*np.clip(1.25-yy/H0,0,1))
depth=np.asarray(Image.fromarray((np.clip(depth,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.6))).astype(float)/255
imp=np.clip(1.3*E+2.4*np.abs(T-np.asarray(Image.fromarray((T*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))).astype(float)/255),0,1)
imp=np.asarray(Image.fromarray((imp*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))).astype(float)/255
warm=np.clip((a[...,0]-a[...,2])/90,0,1)
pts=[];rs=[]
cand=np.random.rand(160000,2)*[W0-16,H0*0.93]+8
for x,y in cand:
    xi,yi=int(x),int(y)
    if not mk[yi,xi]: continue
    r=10.5-5.5*imp[yi,xi]
    if pts:
        P=np.asarray(pts); d=np.hypot(P[:,0]-x,P[:,1]-y)
        if (d<(np.asarray(rs)+r)*0.5).any(): continue
    pts.append((x,y));rs.append(r)
P=np.asarray(pts);R=np.asarray(rs);n=len(P);print('nodes',n)
X=np.round(P[:,0]*10).astype('<u2');Y=np.round(P[:,1]*10).astype('<u2')
xi=P[:,0].astype(int);yi=P[:,1].astype(int)
Z=np.clip(depth[yi,xi]*255,0,255).astype(np.uint8);TN=(T[yi,xi]*255).astype(np.uint8)
SZ=np.clip(R*8,0,255).astype(np.uint8)   # spacing*8
am=((warm[yi,xi]>0.35)&(T[yi,xi]>0.45)&(np.random.rand(n)<0.11))|(np.random.rand(n)<0.02)
AM=am.astype(np.uint8)
# edges: k nearest within radius
edges=set()
D=np.hypot(P[:,None,0]-P[None,:,0],P[:,None,1]-P[None,:,1])
for i in range(n):
    idx=np.argsort(D[i])[1:6]
    for j in idx:
        if D[i,j]<1.75*(R[i]+R[j])/2: edges.add((min(i,j),max(i,j)))
ed=np.array(sorted(edges),dtype='<u2');print('edges',len(ed))
b64=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
open('net_data.js','w').write('const N=%d,NE=%d,SW=%d,SH=%d;const DX="%s",DY="%s",DZ="%s",DT="%s",DS="%s",DA="%s",DE="%s";'%(n,len(ed),W0,H0,b64(X),b64(Y),b64(Z),b64(TN),b64(SZ),b64(AM),b64(ed)))
