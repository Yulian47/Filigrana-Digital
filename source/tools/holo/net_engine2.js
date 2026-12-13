(function(){
function dec(s){var b=atob(s),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u}
var u16=function(s){return new Uint16Array(dec(s).buffer)};
var PX=u16(DX),PY=u16(DY),PZ=dec(DZ),PT=dec(DT),PS=dec(DS),PA=dec(DA),ED=u16(DE);
var cv=document.getElementById('fg-holo');if(!cv)return;
var MOB=Math.min(innerWidth,screen.width||innerWidth)<760||(window.matchMedia&&matchMedia('(pointer:coarse)').matches);
if(MOB){var h0=Math.round(cv.height*560/cv.width);cv.width=560;cv.height=h0}
var NM=MOB?Math.round(N*.62):N;
var cx=cv.getContext('2d'),CW=cv.width,CH=cv.height,vis=false,tab=!document.hidden,O=window.__holoOpts||{};
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var ZM=190,SC=CW/SW*0.92,OX=CW/2,OY=CH*0.5;
var t0=performance.now(),started=false,tS=0;
var rnd=function(i){var s=Math.sin(i*127.1)*43758.5453;return s-Math.floor(s)};
var WX=new Float32Array(N),WY=new Float32Array(N),WZ=new Float32Array(N),PXs=new Float32Array(N),PYs=new Float32Array(N),PDs=new Float32Array(N);
for(var i=0;i<N;i++){WX[i]=PX[i]/10-SW/2;WY[i]=PY[i]/10-SH/2;WZ[i]=PZ[i]/255*ZM-ZM*.45}
var SX=new Float32Array(N),SY=new Float32Array(N),DL=new Float32Array(N);
for(var i=0;i<N;i++){var an=rnd(i+3)*6.283,rd=SW*(.55+rnd(i+5)*.9);SX[i]=WX[i]+Math.cos(an)*rd;SY[i]=WY[i]+Math.sin(an)*rd*.8-SH*.1;
  var dx=WX[i]/SW,dy=WY[i]/SH;DL[i]=rnd(i+9)*.9+Math.hypot(dx,dy)*.5}
var DUR=1.5,TOT=2.9;
function ez(x){x=x<0?0:x>1?1:x;return 1-Math.pow(1-x,3)}
var BLU=[52,124,196],TEAL=[98,204,215],DEEP=[27,106,123],LIGHT=[205,241,244],AMB=[242,170,66];
function mix(a,b,t){return[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t]}
function rgba(c,a){return 'rgba('+(c[0]|0)+','+(c[1]|0)+','+(c[2]|0)+','+a+')'}
function frame(now){
  var t=(now-t0)/1000,ts=started?t-tS:-5;if(O.still)ts=O.ts!==undefined?O.ts:TOT+5;if(reduce)ts=TOT+5;
  cx.globalCompositeOperation='source-over';cx.clearRect(0,0,CW,CH);
  var o=[0,0,0,0],K=SC;
  for(var i=0;i<NM;i++){var p=ez((ts-DL[i])/DUR),sw=(1-p)*Math.sin(p*3.14)*.35;
    var x=SX[i]+(WX[i]-SX[i])*p,y=SY[i]+(WY[i]-SY[i])*p;
    PXs[i]=OX+(x+(WY[i]-y)*sw)*K;PYs[i]=OY+(y-(WX[i]-x)*sw)*K;PDs[i]=p}
  var settled=ts>TOT;
  cx.globalCompositeOperation='lighter';
  var ge=Math.max(0,Math.min(1,(ts-DUR-.5)/1.2));ge=ge*ge*(3-2*ge);
  // network edges
  cx.lineWidth=Math.max(.8,SC*.8);cx.globalAlpha=ge;
  var EB=[[0,70,'rgba(98,204,215,.07)'],[70,130,'rgba(98,204,215,.22)'],[130,190,'rgba(150,226,236,.42)'],[190,256,'rgba(215,246,250,.6)']];
  for(var bi=0;bi<EB.length;bi++){cx.strokeStyle=EB[bi][2];cx.beginPath();
    for(var e=0;e<NE;e++){var a=ED[e*2],b=ED[e*2+1],m=(PT[a]+PT[b])>>1;if(a<NM&&b<NM&&m>=EB[bi][0]&&m<EB[bi][1]){cx.moveTo(PXs[a],PYs[a]);cx.lineTo(PXs[b],PYs[b])}}cx.stroke()}
  cx.globalAlpha=1;
  // triangles
  for(var i=0;i<NM;i++){
    var tn=PT[i]/255,p=PDs[i],sz=PS[i]/8*.78*(.18+1.0*Math.pow(tn,.9))*SC*(.35+.65*p);
    var ph=rnd(i+7)*6.283,a1=ph+rnd(i)*2.1,tw=1;
    var base=PA[i]?AMB:mix(mix(DEEP,BLU,.55*(1-tn)*rnd(i+13)),TEAL,Math.min(1,tn*1.25));if(tn>.8&&!PA[i])base=mix(TEAL,LIGHT,(tn-.8)*3);
    var al=(.12+.88*Math.pow(tn,.85))*tw*Math.min(1,p*1.6);
    cx.fillStyle=rgba(base,al);cx.beginPath();
    for(var k=0;k<3;k++){var ang=a1+k*2.094;cx.lineTo(PXs[i]+Math.cos(ang)*sz,PYs[i]+Math.sin(ang)*sz*.92)}
    cx.closePath();cx.fill();
    if(tn>.45){cx.strokeStyle=rgba(base,al*.7);cx.lineWidth=Math.max(.6,SC*.6);cx.stroke()}}
  // glow
  if(!MOB){cx.globalAlpha=.45;cx.filter='blur('+(CW*.006)+'px)';cx.drawImage(cv,0,0);cx.filter='none';cx.globalAlpha=1}
  if(!reduce&&!O.still&&vis&&tab&&ts<TOT+.3)requestAnimationFrame(frame)}
var running=false;function go(){if(!running){running=true;requestAnimationFrame(function(n){running=false;frame(n)})}}
if(O.still){frame(performance.now())}else{
  if('IntersectionObserver' in window){new IntersectionObserver(function(es){vis=es[0].isIntersecting;if(vis){if(!started){started=true;tS=(performance.now()-t0)/1000}go()}},{threshold:.05}).observe(cv)}else{vis=true}
  document.addEventListener('visibilitychange',function(){tab=!document.hidden;if(tab&&vis)go()});frame(performance.now())}
})();
