(function(){
function dec(s,T){var b=atob(s),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u}
var Z=dec(DZ),TN=dec(DT),EN=dec(DE),MK=dec(DM);var u16=function(s){var u=dec(s);return new Uint16Array(u.buffer)};var OLXa=u16(OLX),OLYa=u16(OLY),OLZa=dec(OLZ),OLBa=dec(OLB);
var cv=document.getElementById('fg-holo');if(!cv)return;
var cx=cv.getContext('2d'),CW=cv.width,CH=cv.height,vis=false,tab=!document.hidden,O=window.__holoOpts||{};
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var ZM=190,F=1150,SC=CW/SW*0.88,OX=CW/2,OY=CH*0.47,N=GW*GH;
var mx=0,my=0,tx=0,ty=0,t0=performance.now();
function pm(e){var r=cv.getBoundingClientRect(),p=e.touches?e.touches[0]:e;tx=((p.clientX-r.left)/r.width-.5)*2;ty=((p.clientY-r.top)/r.height-.5)*2}
cv.addEventListener('pointermove',pm);cv.addEventListener('pointerleave',function(){tx=0;ty=0});
cv.addEventListener('touchmove',function(e){pm(e);e.preventDefault()},{passive:false});
var rnd=function(i){var s=Math.sin(i*127.1)*43758.5453;return s-Math.floor(s)};
// world coordinates
var WX=new Float32Array(N),WY=new Float32Array(N),WZ=new Float32Array(N),YN=new Float32Array(N);
for(var j=0;j<GH;j++)for(var i=0;i<GW;i++){var k=j*GW+i;WX[k]=X0+i*ST-SW/2;WY[k]=Y0+j*ST-SH/2;WZ[k]=Z[k]/255*ZM-ZM*.45;YN[k]=(Y0+j*ST)/SH}
// lighting
var NV=new Float32Array(N),RIM=new Uint8Array(N);
var Lx=-.38,Ly=-.52,Lz=.76,ll=Math.sqrt(Lx*Lx+Ly*Ly+Lz*Lz);Lx/=ll;Ly/=ll;Lz/=ll;
function zat(i,j){i=Math.max(0,Math.min(GW-1,i));j=Math.max(0,Math.min(GH-1,j));var k=j*GW+i;return MK[k]?WZ[k]:null}
for(var j=0;j<GH;j++)for(var i=0;i<GW;i++){var k=j*GW+i;if(!MK[k])continue;
  var zc=WZ[k],a=zat(i+1,j),b=zat(i-1,j),c=zat(i,j+1),d=zat(i,j-1);
  var dx=((a===null?zc:a)-(b===null?zc:b))/(2*ST),dy=((c===null?zc:c)-(d===null?zc:d))/(2*ST);
  var nl=Math.sqrt(dx*dx+dy*dy+1),nx=-dx/nl,ny=-dy/nl,nz=1/nl;
  var sh=Math.max(0,nx*Lx+ny*Ly+nz*Lz);
  var rimn=Math.pow(Math.max(0,1-nz),1.1)*1.6;
  var bnd=false;RIM[k]=0;
  var tn=TN[k]/255,v=.06+.22*sh+.95*Math.pow(tn,1.05)+.26*Math.min(1,rimn)+.18*(EN[k]/255);
  NV[k]=Math.min(1,v)}
var LV=9,segs=[];for(var l=0;l<LV;l++)segs.push([]);var rimSeg=[],rowStart=new Int32Array(GH+1);
var segRows=[];for(var l=0;l<LV;l++)segRows.push([]);
function addSeg(k1,k2,j){var yn=YN[k1];var fade=yn>.84?Math.max(0,1-(yn-.84)/.14):1;if(fade<.08)return;
  if(RIM[k1]&&RIM[k2]){rimSeg.push(k1,k2,j);return}
  var v=(NV[k1]+NV[k2])/2*fade,l=Math.min(LV-1,Math.max(0,Math.round(Math.pow(Math.min(1,v),1.15)*(LV-1))));segs[l].push(k1,k2,j)}
for(var j=0;j<GH;j++)for(var i=0;i<GW;i++){var k=j*GW+i;if(!MK[k])continue;
  if(i+1<GW&&MK[k+1])addSeg(k,k+1,j);if(j+1<GH&&MK[k+GW])addSeg(k,k+GW,j)}
var col=[];for(var k=0;k<LV;k++){var u=k/(LV-1),r,g,b;
  if(u<.45){var q=u/.45;r=14+q*(26-14);g=52+q*(112-52);b=120+q*(196-120)}else if(u<.8){var q=(u-.45)/.35;r=26+q*(98-26);g=112+q*(204-112);b=196+q*(222-196)}else{var q=(u-.8)/.2;r=98+q*(220-98);g=204+q*(246-204);b=222+q*(252-222)}
  col.push('rgba('+Math.round(r)+','+Math.round(g)+','+Math.round(b)+','+(.16+.8*u)+')')}
var parts=[];for(var i=0;i<110;i++)parts.push({x:(rnd(i)-.5)*SW*1.25,y:rnd(i+300)*SH*1.1-SH*.55,z:(rnd(i+600)-.5)*260,v:.15+rnd(i+900)*.5,s:1+rnd(i+1200)*2.2,a:rnd(i+1500)<.15});
var PXs=new Float32Array(N),PYs=new Float32Array(N);
function frame(now){
  var t=(now-t0)/1000;mx+=(tx-mx)*.07;my+=(ty-my)*.07;
  var yaw=O.yaw!==undefined?O.yaw:(reduce?0.12:Math.sin(t*.55)*.30)+mx*.55,pit=O.pitch!==undefined?O.pitch:my*.18+.03;
  var cyw=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pit),sp=Math.sin(pit);
  cx.globalCompositeOperation='source-over';cx.clearRect(0,0,CW,CH);
  var gr=cx.createRadialGradient(OX,OY*1.05,20,OX,OY*1.05,CW*.5);gr.addColorStop(0,'rgba(40,130,215,.16)');gr.addColorStop(1,'rgba(40,130,215,0)');cx.fillStyle=gr;cx.fillRect(0,0,CW,CH);
  var by=CH*.93,bg=cx.createLinearGradient(0,by,0,CH*.25);bg.addColorStop(0,'rgba(98,204,215,.2)');bg.addColorStop(1,'rgba(98,204,215,0)');
  cx.save();cx.filter='blur('+(CW*.02)+'px)';cx.fillStyle=bg;cx.beginPath();cx.moveTo(OX-CW*.30,by);cx.lineTo(OX-CW*.12,CH*.25);cx.lineTo(OX+CW*.12,CH*.25);cx.lineTo(OX+CW*.30,by);cx.closePath();cx.fill();cx.restore();
  cx.globalCompositeOperation='lighter';
  for(var k=0;k<5;k++){var R=SW*(.20+.065*k),al=.55-k*.07;cx.strokeStyle='rgba(98,204,215,'+al+')';cx.lineWidth=(k%2?.7:1.3)*SC*1.6;cx.beginPath();
    for(var a=0;a<=64;a++){var th=a/64*6.2832+t*(.15+k*.05)*(k%2?-1:1),X=Math.cos(th)*R,Zr=Math.sin(th)*R*.5,Y=SH*.5+10;
      var x1=X*cyw+Zr*sy,z1=-X*sy+Zr*cyw,y1=Y*cp-z1*sp,z2=Y*sp+z1*cp,p=F/(F-z2),px=OX+x1*SC*p,py=OY+y1*SC*p;a?cx.lineTo(px,py):cx.moveTo(px,py)}cx.stroke()}
  var bandN=((t*.22)%1.5)-.25,gt=Math.floor(t*.9),gl=!O.still&&(gt%5===0)&&((t*.9)%1<.16);
  var gy0=SH*(.2+.6*rnd(gt)),gh=SH*.045,gdx=(rnd(gt+7)-.5)*46;
  for(var k=0;k<N;k++){if(!MK[k])continue;var x=WX[k],y=WY[k],z=WZ[k];
    if(gl&&(YN[k]*SH)>gy0&&(YN[k]*SH)<gy0+gh)x+=gdx;
    var x1=x*cyw+z*sy,z1=-x*sy+z*cyw,y1=y*cp-z1*sp,z2=y*sp+z1*cp,p=F/(F-z2);PXs[k]=OX+x1*SC*p;PYs[k]=OY+y1*SC*p}
  cx.lineWidth=Math.max(.9,SC*.95);cx.lineCap='round';
  for(var l=0;l<LV;l++){var s=segs[l];if(!s.length)continue;cx.strokeStyle=col[l];cx.beginPath();for(var q=0;q<s.length;q+=3){var a=s[q],b=s[q+1];cx.moveTo(PXs[a],PYs[a]);cx.lineTo(PXs[b],PYs[b])}cx.stroke()}
  // neon silhouette (smooth polyline)
  cx.lineWidth=Math.max(1.8,SC*3.4);cx.lineJoin='round';cx.strokeStyle='rgba(120,215,250,.95)';cx.beginPath();var st=true;
  for(var q=0;q<OL_N;q++){var x=OLXa[q]/10-SW/2,y=OLYa[q]/10-SH/2,z=OLZa[q]/255*ZM-ZM*.45;var x1=x*cyw+z*sy,z1=-x*sy+z*cyw,y1=y*cp-z1*sp,z2=y*sp+z1*cp,p=F/(F-z2),px=OX+x1*SC*p,py=OY+y1*SC*p;
    if(st||OLBa[q-1]){cx.moveTo(px,py);st=false}else cx.lineTo(px,py)}
  cx.stroke();
  // scan band highlight
  cx.lineWidth=Math.max(1.2,SC*1.4);cx.strokeStyle='rgba(215,246,250,.55)';cx.beginPath();
  for(var l=0;l<LV;l++){var s=segs[l];for(var q=0;q<s.length;q+=3){var a=s[q],d=YN[a]-bandN;if(d>-.014&&d<.014){var b=s[q+1];cx.moveTo(PXs[a],PYs[a]);cx.lineTo(PXs[b],PYs[b])}}}cx.stroke();
  for(var i=0;i<parts.length;i++){var q=parts[i];var yy=((q.y-t*q.v*40)%(SH*1.1)+SH*1.1)%(SH*1.1)-SH*.55;
    var x1=q.x*cyw+q.z*sy,z1=-q.x*sy+q.z*cyw,p=F/(F-z1),px=OX+x1*SC*p,py=OY+yy*SC*p,s=q.s*SC*p*1.5;
    cx.fillStyle=q.a?'rgba(242,170,66,.75)':'rgba(98,204,215,.65)';cx.fillRect(px-s/2,py-s/2,s,s)}
  cx.globalCompositeOperation='lighter';cx.globalAlpha=.5;cx.filter='blur('+(CW*.007)+'px)';cx.drawImage(cv,0,0);cx.filter='blur('+(CW*.03)+'px)';cx.globalAlpha=.32;cx.drawImage(cv,0,0);cx.filter='none';cx.globalAlpha=1;
  cx.globalCompositeOperation='destination-out';cx.fillStyle='rgba(0,0,0,.16)';for(var y=0;y<CH;y+=Math.round(CH/300))cx.fillRect(0,y,CW,Math.max(1,Math.round(CH/700)));cx.globalCompositeOperation='source-over';
  if(!reduce&&!O.still&&vis&&tab)requestAnimationFrame(frame)}
var running=false;function go(){if(!running){running=true;requestAnimationFrame(function(n){running=false;frame(n)})}}
if(O.still){frame(performance.now())}else{
  if('IntersectionObserver' in window){new IntersectionObserver(function(es){vis=es[0].isIntersecting;if(vis)go()},{threshold:.05}).observe(cv)}else{vis=true}
  document.addEventListener('visibilitychange',function(){tab=!document.hidden;if(tab&&vis)go()});frame(performance.now())}
})();
