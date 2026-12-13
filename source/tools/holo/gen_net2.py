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
EYES=[(360,328),(515,331)]
eyeg=np.zeros((H0,W0))
for ex,ey in EYES: eyeg+=np.exp(-(((xx-ex)/44)**2+((yy-ey)/26)**2))
brow=np.zeros((H0,W0))
for ex,ey in [(350,292),(520,292)]: brow+=np.exp(-(((xx-ex)/70)**2+((yy-ey)/16)**2))
eyeg=np.clip(eyeg,0,1);brow=np.clip(brow,0,1)
imp=np.clip(imp+0.2*eyeg+0.15*brow,0,1)
def eyesyn(ex,ey):
    global T
    dx=(xx-ex);dy=(yy-ey)
    op=np.clip(1-np.sqrt((dx/38.)**2+(dy/11.5)**2),0,1);op=np.clip(op*3.2,0,1)   # eye opening (feathered)
    r=np.hypot(dx,dy)
    syn=np.full_like(T,0.50)                       # sclera
    syn=np.where(r<11.5,0.50,syn)                  # limbus ring
    syn=np.where(r<10.0,0.22,syn)                  # iris
    syn=np.where(r<5.0,0.08,syn)                   # pupil
    syn=np.where(np.hypot(dx+4.5,dy+4.5)<2.2,0.80,syn)  # catchlight
    syn=np.where(np.abs(dy)>(11.0*np.sqrt(np.clip(1-(dx/38.)**2,0,1))),0.12,syn)  # lid edge
    T=np.clip(T*(1-0.5*op)+syn*0.5*op,0,1)
for ex,ey in EYES: eyesyn(ex,ey)
T=np.clip(T+0.35*brow*E,0,1)
RR=np.clip(9.4-5.8*imp,3.0,10)*(1-0.18*eyeg)*(1-0.08*brow)
RR=np.clip(RR,2.8,10)
CS=3.0;gw=int(W0/CS)+2;gh=int(H0/CS)+2
grid=[[] for _ in range(gw*gh)]
pts=[];rs=[]
cand=np.random.rand(520000,2)*[W0-16,H0*0.93]+8
for x,y in cand:
    xi,yi=int(x),int(y)
    if not mk[yi,xi]: continue
    r=RR[yi,xi];ok=True
    cx0=int(x/CS);cy0=int(y/CS);k=int((r+10)*0.5/CS)+1
    for gy_ in range(max(0,cy0-k),min(gh,cy0+k+1)):
        for gx_ in range(max(0,cx0-k),min(gw,cx0+k+1)):
            for q in grid[gy_*gw+gx_]:
                if np.hypot(pts[q][0]-x,pts[q][1]-y)<(rs[q]+r)*0.5: ok=False;break
            if not ok:break
        if not ok:break
    if ok:
        grid[cy0*gw+cx0].append(len(pts));pts.append((x,y));rs.append(r)
P=np.asarray(pts);R=np.asarray(rs);n=len(P);print('nodes',n)
X=np.round(P[:,0]*10).astype('<u2');Y=np.round(P[:,1]*10).astype('<u2')
xi=P[:,0].astype(int);yi=P[:,1].astype(int)
Z=np.clip(depth[yi,xi]*255,0,255).astype(np.uint8);TN=(T[yi,xi]*255).astype(np.uint8)
SZ=np.clip(R*8,0,255).astype(np.uint8)   # spacing*8
am=((warm[yi,xi]>0.35)&(T[yi,xi]>0.45)&(np.random.rand(n)<0.15))|(np.random.rand(n)<0.02)
AMk=eyeg[yi,xi]<0.3
am=am&AMk
AM=am.astype(np.uint8)
# edges: k nearest within radius
edges=set()
from scipy.spatial import cKDTree
tr=cKDTree(P);dd,ii=tr.query(P,k=6)
for i in range(n):
    for d_,j in zip(dd[i][1:],ii[i][1:]):
        if d_<1.75*(R[i]+R[j])/2: edges.add((min(i,j),max(i,j)))
ed=np.array(sorted(edges),dtype='<u2');print('edges',len(ed))
b64=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
open('net_data.js','w').write('const N=%d,NE=%d,SW=%d,SH=%d;const DX="%s",DY="%s",DZ="%s",DT="%s",DS="%s",DA="%s",DE="%s";'%(n,len(ed),W0,H0,b64(X),b64(Y),b64(Z),b64(TN),b64(SZ),b64(AM),b64(ed)))
