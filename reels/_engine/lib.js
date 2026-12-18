const W=1080,H=1920,cv=document.getElementById('c'),g=cv.getContext('2d');
const TH={dark:{bg:'#0c2a22',ink:'#f4f1ea',acc:'#4ff0a0',at:'#4ff0a0',mid:'#2f8f66',dim:'#2c5347',mut:'#a9b8b0',card:'#143a30',on:'#0c2a22',grid:'#123329'},
light:{bg:'#f6f3ec',ink:'#0f2920',acc:'#4ff0a0',at:'#0b7a52',mid:'#2f8f66',dim:'#cfd0c6',mut:'#66736c',card:'#e9e6dc',on:'#0f2920',grid:'#eeeae0'},
green:{bg:'#0b4f39',ink:'#f6f3ec',acc:'#4ff0a0',at:'#4ff0a0',mid:'#7fc7a4',dim:'#2a6f57',mut:'#bcd2c6',card:'#0f5f45',on:'#0c2a22',grid:'#10573f'}};
let P,D,T=0,WD;
const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x, eo=p=>1-Math.pow(1-cl(p),3), io=p=>{p=cl(p);return p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2}, mix=(a,b,p)=>a+(b-a)*p;
const bk=p=>{p=cl(p);const c=1.4;return p==0?0:1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const N=s=>s.toLowerCase().replace(/[^a-z0-9%&$]/g,'');
// time of a phrase inside beat b
const cache={};function C(b,ph){const k=b+ph;if(k in cache)return cache[k];const t=ph.split(' ').map(N),w=WD.filter(x=>x[3]==b),n=w.map(x=>N(x[0]));
 for(let i=0;i<=n.length-t.length;i++){let ok=1;for(let j=0;j<t.length;j++)if(n[i+j]!=t[j]){ok=0;break}if(ok)return cache[k]=w[i][1]}throw Error('cue '+b+' '+ph)}
const A=(t0,d=.45)=>eo((T-t0)/d), B=(t0,d=.5)=>bk((T-t0)/d), pulse=(t0,d=.6)=>{const q=(T-t0)/d;return q>0&&q<1?Math.sin(Math.PI*q):0};
function rr(x,y,w,h,r=10,f,s,lw=4){g.beginPath();g.roundRect(x,y,w,h,r);if(f){g.fillStyle=f;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=lw;g.stroke()}}
function ln(x1,y1,x2,y2,c,w=5,p=1){g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(x1,y1);g.lineTo(mix(x1,x2,p),mix(y1,y2,p));if(p>0)g.stroke()}
function ci(x,y,r,f,s,lw=5){g.beginPath();g.arc(x,y,Math.max(0,r),0,7);if(f){g.fillStyle=f;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=lw;g.stroke()}}
function arc(x,y,r,a,b,c,w){if(b<=a)return;g.strokeStyle=c;g.lineWidth=w;g.lineCap='butt';g.beginPath();g.arc(x,y,r,a*2*Math.PI-Math.PI/2,b*2*Math.PI-Math.PI/2);g.stroke()}
function tx(s,x,y,sz,c,o={}){g.globalAlpha*=(o.a??1);g.font=`${o.w||500} ${sz}px ${o.f||'SG'}`;g.fillStyle=c;g.textAlign=o.al||'left';g.textBaseline='alphabetic';g.letterSpacing=(o.ls??(sz>60?-sz*.035:0))+'px';g.fillText(s,x,y);g.letterSpacing='0px';if((o.a??1)>0)g.globalAlpha/=(o.a??1)}
function lay(a,f,dx=0,dy=0,s=1,ox=540,oy=960){if(a<=0.002)return;g.save();g.globalAlpha*=cl(a);g.translate(dx,dy);if(s!=1){g.translate(ox,oy);g.scale(s,s);g.translate(-ox,-oy)}f();g.restore()}
const up=(t0,f,d=.45)=>{const p=A(t0,d);lay(p,f,0,(1-p)*36)};
const num=(v,t0,d=.8)=>Math.round(v*A(t0,d)).toLocaleString('en-US');
function chip(s,x,y,t0,o={}){up(t0,()=>{g.font='500 38px SG';const w=g.measureText(s).width+56;rr(x,y,w,72,36,o.f||P.card,o.s);tx(s,x+28,y+49,38,o.c||P.ink)})}
function fig(x,y,s,c,c2){ci(x,y-118*s,26*s,c);g.fillStyle=c2||c;g.beginPath();g.moveTo(x-42*s,y);g.lineTo(x-42*s,y-44*s);g.arc(x,y-44*s,42*s,Math.PI,0);g.lineTo(x+42*s,y);g.closePath();g.fill()}
// ---------- heroes
function truck(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s*(o.flip?-1:1),s);const b=(o.mv?Math.sin(T*17)*2:0);const f=o.c||P.acc,k=o.k||P.mid,w=P===TH.light?P.ink:'#06150f';
 if(o.mv)for(let i=0;i<3;i++){const L=70+20*Math.sin(T*9+i*2);ln(-330-L,-190+i*55,-330,-190+i*55,P.mid,6)}
 g.translate(0,b);rr(-300,-260,390,215,14,f);if(o.ribs!==0)for(let i=1;i<6;i++)ln(-300+i*65,-240,-300+i*65,-68,k,3);
 g.fillStyle=k;g.beginPath();g.moveTo(104,-45);g.lineTo(104,-205);g.quadraticCurveTo(104,-215,114,-215);g.lineTo(188,-215);g.lineTo(240,-130);g.lineTo(262,-118);g.lineTo(262,-45);g.closePath();g.fill();
 g.fillStyle=P.ink;g.beginPath();g.moveTo(142,-188);g.lineTo(180,-188);g.lineTo(212,-130);g.lineTo(142,-130);g.closePath();g.fill();
 if(o.face){ci(170,-148,15,P===TH.light?'#f0c9a4':'#0c2a22')}
 rr(-300,-50,562,16,4,w);g.translate(0,-b);
 for(const wx of[-225,-135,190]){ci(wx,-22,38,w);ci(wx,-22,17,P.mut);const a=(o.mv?T*9:0);for(let i=0;i<3;i++)ln(wx,-22,wx+14*Math.cos(a+i*2.09),-22+14*Math.sin(a+i*2.09),w,4)}g.restore()}
function watch(x,y,r,o={}){g.save();g.translate(x,y);g.rotate(o.rot||0);const k=P===TH.light?P.ink:'#f4f1ea';rr(-r*.13,-r*1.3,r*.26,r*.25,8,P.mid);rr(-r*.22,-r*1.42,r*.44,r*.16,10,k);
 g.save();g.rotate(.7);rr(-r*.08,-r*1.2,r*.16,r*.2,6,k);g.restore();ci(0,0,r*1.06,k);ci(0,0,r*.94,o.face||P.card);
 for(let i=0;i<60;i++){const a=i/60*6.283,q=i%5?.87:.82;ln(Math.sin(a)*r*q,-Math.cos(a)*r*q,Math.sin(a)*r*.9,-Math.cos(a)*r*.9,P.mut,i%5?2:5)}
 if(o.draw)o.draw(r);const a=o.hand??(T*.9);if(o.hand!==null){ln(-Math.sin(a)*r*.14,Math.cos(a)*r*.14,Math.sin(a)*r*.74,-Math.cos(a)*r*.74,P.at,Math.max(5,r*.035));ci(0,0,r*.06,P.at)}g.restore()}
function arm(x,y,s,q=[0,0,0],o={}){g.save();g.translate(x,y);g.scale(s,s);const f=o.c||P.acc,k=P.mid,j=P===TH.light?P.ink:'#f4f1ea';
 rr(-95,-34,190,34,8,j);g.fillStyle=k;g.beginPath();g.moveTo(-62,-34);g.lineTo(-42,-120);g.lineTo(42,-120);g.lineTo(62,-34);g.fill();g.translate(0,-130);
 const a1=-.35+q[0],a2=1.5+q[1],a3=1.0+q[2];const seg=(a,L,w)=>{g.rotate(a);rr(-w/2,-L,w,L,w/2,f);ci(0,0,w*.62,j);ci(0,0,w*.28,k);g.translate(0,-L)};
 seg(a1,270,66);seg(a2,230,52);g.rotate(a3);rr(-20,-70,40,74,10,f);ci(0,0,30,j);ci(0,0,13,k);g.translate(0,-70);rr(-46,-16,92,18,5,j);const z=o.grip??22;rr(-z-14,-62,14,50,4,j);rr(z,-62,14,50,4,j);if(o.hold){rr(-24,-92,48,48,6,o.hold)}g.restore()}
// ---------- camera: stations in one world
function stations(S){let i=0;while(i+1<S.length&&T>=S[i+1].t-.3)i++;const cur=S[i],pr=S[i-1],mv=pr?io((T-(cur.t-.3))/.85):1;let x=0,y=0;const pos=S.map(s=>{x+=s.d[0]*1080;y+=s.d[1]*1920;return[x,y]});
 const cx=pr?mix(pos[i-1][0],pos[i][0],mv):pos[i][0],cy=pr?mix(pos[i-1][1],pos[i][1],mv):pos[i][1];
 g.strokeStyle=P.grid;g.lineWidth=2;const ox=-((cx*.9)%90+90)%90,oy=-((cy*.9)%90+90)%90;for(let a=ox;a<W;a+=90){g.beginPath();g.moveTo(a,0);g.lineTo(a,H);g.stroke()}for(let b=oy;b<H;b+=90){g.beginPath();g.moveTo(0,b);g.lineTo(W,b);g.stroke()}
 for(const j of[i-1,i])if(j>=0&&(j==i||mv<1)){g.save();g.translate(pos[j][0]-cx,pos[j][1]-cy);const z=1+.03*cl((T-S[j].t)/8);g.translate(540,900);g.scale(z,z);g.translate(-540,-900);S[j].f();g.restore()}}
// hero keyframes [t,x,y,s,extra]
function hk(K,d=.85){let i=0;while(i+1<K.length&&T>=K[i+1][0]-.3)i++;if(!i)return K[0].slice(1,4);const p=io((T-(K[i][0]-.3))/d);return[1,2,3].map(j=>mix(K[i-1][j],K[i][j],p))}
function captions(){let ch=[],cur=[];for(const w of WD){if(cur.length&&cur[0][3]!=w[3]){ch.push(cur);cur=[]}cur.push(w);if(cur.length==4||/[.,?!]$/.test(w[0])){ch.push(cur);cur=[]}}if(cur.length)ch.push(cur);
 for(let i=0;i<ch.length;i++){const c=ch[i],e=ch[i+1]?ch[i+1][0][1]-.04:1e9;if(T>=c[0][1]-.04&&T<Math.min(e,c[c.length-1][2]+.5)){g.font='600 58px SG';g.letterSpacing='-1px';const sp=17,ws=c.map(w=>g.measureText(w[0]).width);let tw=ws.reduce((a,b)=>a+b,0)+sp*(c.length-1),k=Math.min(1,860/tw);const p=A(c[0][1]-.04,.16);g.save();g.globalAlpha=p;g.translate(510,212);g.scale(k*(.94+.06*p),k*(.94+.06*p));let x=-tw/2;c.forEach((w,j)=>{const on=T>=w[1]&&T<(c[j+1]?c[j+1][1]:w[2]+.2);if(on){rr(x-10,-54,ws[j]+20,74,12,P.acc)}tx(w[0],x,0,58,on?P.on:P.ink,{w:600,ls:-1});x+=ws[j]+sp});g.restore();return}}}
let LOGO;function logo(x,y,w,c){const o=document.createElement('canvas');o.width=1368;o.height=176;const q=o.getContext('2d');q.drawImage(LOGO,0,0);q.globalCompositeOperation='source-in';q.fillStyle=c;q.fillRect(0,0,1368,176);g.drawImage(o,x,y,w,w*176/1368)}
function door(b,word,sub,t){const p=io((T-t+.15)/.6);if(p<=0)return;const y=mix(1960,1130,p);g.fillStyle=P.acc;g.fillRect(0,y,W,H-y);tx('Comment',90,y+150,74,P.on);g.font='500 74px SG';const x=90+g.measureText('Comment').width+6;g.save();const s=1+.06*pulse(C(b,word),.7);g.font='700 74px SG';g.translate(x,y+150);g.scale(s,s);tx(word,0,0,86,P.on,{w:700});g.restore();tx(sub,90,y+225,42,P.on,{w:400});logo(90,y+320,420,P.on)}
function setup(d,img){D=d;P=TH[d.theme];WD=d.words;LOGO=img;for(const k in cache)delete cache[k];window.SC=window.TOP[d.topic](d.variant)}
function draw(t){T=t;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle=P.bg;g.fillRect(0,0,W,H);SC();{const h=g.createLinearGradient(0,250,0,300);h.addColorStop(0,P.bg);h.addColorStop(1,P.bg+'00');g.fillStyle=P.bg;g.fillRect(0,0,W,250);g.fillStyle=h;g.fillRect(0,250,W,50)}captions()}
window.TOP={};
window.batch=(a,n,fps)=>{const o=[];for(let i=0;i<n;i++){draw((a+i)/fps);o.push(cv.toDataURL('image/jpeg',.93).slice(23))}return o};
