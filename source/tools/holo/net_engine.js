(function(){
function dec(s){var b=atob(s),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u}
var u16=function(s){return new Uint16Array(dec(s).buffer)};
var PX=u16(DX),PY=u16(DY),PZ=dec(DZ),PT=dec(DT),PS=dec(DS),PA=dec(DA),ED=u16(DE);
var cv=document.getElementById('fg-holo');if(!cv)return;
var cx=cv.getContext('2d'),CW=cv.width,CH=cv.height,vis=false,tab=!document.hidden,O=window.__holoOpts||{};
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var ZM=190,F=1150,SC=CW/SW*0.9,OX=CW/2,OY=CH*0.5;
var mx=0,my=0,tx=0,ty=0,t0=performance.now();
function pm(e){var r=cv.getBoundingClientRect(),p=e.touches?e.touches[0]:e;tx=((p.clientX-r.left)/r.width-.5)*2;ty=((p.clientY-r.top)/r.height-.5)*2}
cv.addEventListener('pointermove',pm);cv.addEventListener('pointerleave',function(){tx=0;ty=0});
cv.addEventListener('touchmove',function(e){pm(e);e.preventDefault()},{passive:false});
var rnd=function(i){var s=Math.sin(i*127.1)*43758.5453;return s-Math.floor(s)};
var WX=new Float32Array(N),WY=new Float32Array(N),WZ=new Float32Array(N),PXs=new Float32Array(N),PYs=new Float32Array(N),PDs=new Float32Array(N);
for(var i=0;i<N;i++){WX[i]=PX[i]/10-SW/2;WY[i]=PY[i]/10-SH/2;WZ[i]=PZ[i]/255*ZM-ZM*.45}
// floating dim tetrahedra (like the site hero)
var deco=[];for(var i=0;i<9;i++)deco.push({x:(rnd(i+11)-.5)*SW*1.3,y:(rnd(i+31)-.5)*SH*1.1,z:(rnd(i+51)-.5)*300,s:30+rnd(i+71)*55,p:rnd(i+91)*6.28,w:.15+rnd(i+111)*.25});
var TEAL=[98,204,215],DEEP=[27,106,123],LIGHT=[205,241,244],AMB=[242,170,66];
function mix(a,b,t){return[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t]}
function rgba(c,a){return 'rgba('+(c[0]|0)+','+(c[1]|0)+','+(c[2]|0)+','+a+')'}
function frame(now){
  var t=(now-t0)/1000;mx+=(tx-mx)*.07;my+=(ty-my)*.07;
  var yaw=O.yaw!==undefined?O.yaw:(reduce?0.12:Math.sin(t*.5)*.32)+mx*.6,pit=O.pitch!==undefined?O.pitch:my*.2+.03;
  var cyw=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pit),sp=Math.sin(pit);
  cx.globalCompositeOperation='source-over';cx.clearRect(0,0,CW,CH);
  var gr=cx.createRadialGradient(OX,OY,20,OX,OY,CW*.55);gr.addColorStop(0,'rgba(40,130,160,.14)');gr.addColorStop(1,'rgba(40,130,160,0)');cx.fillStyle=gr;cx.fillRect(0,0,CW,CH);
  function proj(x,y,z,o){var x1=x*cyw+z*sy,z1=-x*sy+z*cyw,y1=y*cp-z1*sp,z2=y*sp+z1*cp,p=F/(F-z2);o[0]=OX+x1*SC*p;o[1]=OY+y1*SC*p;o[2]=p;o[3]=z2}
  var o=[0,0,0,0];
  // deco tetrahedra (dim, behind)
  for(var d=0;d<deco.length;d++){var q=deco[d];proj(q.x,q.y+Math.sin(t*q.w+q.p)*14,q.z-140,o);var s=q.s*SC*o[2],a=t*q.w+q.p;
    cx.fillStyle='rgba(70,86,60,.28)';cx.beginPath();for(var k=0;k<3;k++){var ang=a+k*2.094;cx.lineTo(o[0]+Math.cos(ang)*s,o[1]+Math.sin(ang)*s*.8)}cx.closePath();cx.fill();
    cx.strokeStyle='rgba(98,204,215,.12)';cx.lineWidth=1;cx.stroke()}
  for(var i=0;i<N;i++){proj(WX[i],WY[i],WZ[i],o);PXs[i]=o[0];PYs[i]=o[1];PDs[i]=o[2]}
  cx.globalCompositeOperation='lighter';
  // network edges
  cx.lineWidth=Math.max(.8,SC*.9);
  var EB=[[0,70,'rgba(98,204,215,.07)'],[70,130,'rgba(98,204,215,.22)'],[130,190,'rgba(150,226,236,.42)'],[190,256,'rgba(215,246,250,.6)']];
  for(var bi=0;bi<EB.length;bi++){cx.strokeStyle=EB[bi][2];cx.beginPath();
    for(var e=0;e<NE;e++){var a=ED[e*2],b=ED[e*2+1],m=(PT[a]+PT[b])>>1;if(m>=EB[bi][0]&&m<EB[bi][1]){cx.moveTo(PXs[a],PYs[a]);cx.lineTo(PXs[b],PYs[b])}}cx.stroke()}
  // spinning triangles
  for(var i=0;i<N;i++){
    var tn=PT[i]/255,sz=PS[i]/8*.78*(.18+1.0*Math.pow(tn,.9))*SC*PDs[i];
    var w=.5+rnd(i)*.9,ph=rnd(i+7)*6.28;
    var a1=t*w+ph,b1=t*w*.7+ph*1.7;
    var nz=Math.cos(a1)*Math.cos(b1),flat=.25+.75*Math.abs(nz);   // spin / tumble -> facet shading
    var base=PA[i]?AMB:mix(DEEP,TEAL,Math.min(1,tn*1.25));if(tn>.8&&!PA[i])base=mix(TEAL,LIGHT,(tn-.8)*3);
    var al=(.10+.90*Math.pow(tn,.85))*(.55+.45*flat);
    cx.fillStyle=rgba(base,al);cx.beginPath();
    var sa=a1,sq=.45+.55*Math.abs(Math.cos(b1));
    for(var k=0;k<3;k++){var ang=sa+k*2.094;cx.lineTo(PXs[i]+Math.cos(ang)*sz,PYs[i]+Math.sin(ang)*sz*sq)}
    cx.closePath();cx.fill();
    if(tn>.45){cx.strokeStyle=rgba(base,al*.7);cx.lineWidth=Math.max(.7,SC*.7);cx.stroke()}}
  // glow
  cx.globalAlpha=.55;cx.filter='blur('+(CW*.008)+'px)';cx.drawImage(cv,0,0);cx.filter='none';cx.globalAlpha=1;
  if(!reduce&&!O.still&&vis&&tab)requestAnimationFrame(frame)}
var running=false;function go(){if(!running){running=true;requestAnimationFrame(function(n){running=false;frame(n)})}}
if(O.still){frame(performance.now())}else{
  if('IntersectionObserver' in window){new IntersectionObserver(function(es){vis=es[0].isIntersecting;if(vis)go()},{threshold:.05}).observe(cv)}else{vis=true}
  document.addEventListener('visibilitychange',function(){tab=!document.hidden;if(tab&&vis)go()});frame(performance.now())}
})();
