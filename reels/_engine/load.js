TOP.load=v=>{
const c=C,b0=0;
const t1=c(1,v=='b'?"Here's why.":"Here's how."),t2=c(2,'Ten hours'),t3=c(3,'So why'),t4=c(4,'So go'),t5=c(5,"It's a"),t5b=c(5,'You could buy'),t6=c(6,'We did'),t6b=c(6,"Here's my"),t7=c(7,'The load'),td=c(7,'Comment');
const road=y=>{ln(40,y,1040,y,P.dim,6);for(let i=0;i<9;i++)ln(60+i*115,y+26,110+i*115,y+26,P.dim,4)};
const ware=(x,y,o={})=>{rr(x,y-470,420,470,8,P.card);rr(x,y-500,420,44,6,P.mid);rr(x+40,y-330,190,330,6,P===TH.light?P.ink:'#06150f');for(let i=0;i<4;i++)ln(x+40,y-320+i*34,x+230,y-320+i*34,P.dim,4);for(let i=0;i<3;i++)rr(x+265+(i%3)*48,y-400,34,44,4,P.dim)};
const hookS={a(){const n=c(0,'ten trucks.'),o=c(0,'One of'),nb=c(0,'And nobody');for(let i=0;i<10;i++){const x=300+(i%2)*440,y=500+Math.floor(i/2)*180,p=A(n-.35+i*.07,.5),pk=i==9;if(i==9)continue;lay(p,()=>truck(x+(1-p)*-500,y,.52,{mv:1,ribs:0}))}
 const dy=A(nb);for(let i=0;i<3;i++)up(nb+i*.18,()=>{fig(110+i*85,1520,.75,P.mut,P.dim);},.3)},
b(){const s=c(0,'go stand'),h=c(0,'for an');road(1290);ware(30,1290);up(s,()=>{fig(395,1288,1.15,P.ink,P.mid);rr(420,1180,58,76,6,P.ink);for(let i=0;i<3;i++)ln(431,1200+i*18,465,1200+i*18,P.bg,4)});up(h,()=>{ci(240,560,120,P.card,P.ink,10);arc(240,560,78,0,A(h,1.2),P.at,44);tx('1 hour',390,580,64,P.ink)})
 const q=A(c(0,'another truck,'),.4),z=A(s,.4);lay(q*(1-z*.75),()=>{g.save();g.setLineDash([16,12]);rr(560,760,370,210,16,null,P.mut,6);g.restore();tx('+1',745,905,110,P.mut,{al:'center'})});ln(540,990,950,740,P.at,14,z)},
c(){const s=c(0,'$87,500'),w=c(0,'a 20'),f=c(0,'a ten-truck');up(s,()=>{tx('$'+num(87500,s,1),90,640,210,P.at,{w:500});tx('a year',98,730,62,P.ink)},.2);up(w,()=>{ci(830,860,120,P.card,P.ink,10);arc(830,860,80,0,A(w,.9)/3,P.at,50);tx('20 min',830,1050,52,P.ink,{al:'center'})});for(let i=0;i<10;i++)up(f+i*.05,()=>truck(170+(i%5)*175,1420+Math.floor(i/5)*130,.24,{ribs:0,c:P.mid,k:P.dim}))}};
const S=[
{t:0,d:[0,0],f:hookS[v]},
{t:t1,d:[0,1],f(){const w=c(1,'waits 20'),l=c(1,'Three loads'),x10=c(1,'Ten trucks.'),e=c(1,"That's ten");road(1290);ware(30,1290);
 for(let i=0;i<3;i++){const on=i==0?w:l+i*.25;up(on,()=>{const x=190+i*270;ci(x,560,104,P.card,P.ink,8);arc(x,560,66,0,A(on,.9)/3,P.at,52);tx('20',x,575,58,P.ink,{al:'center',w:600});tx('min',x,615,30,P.ink,{al:'center'})})}
 up(x10,()=>{tx('x 10 trucks',90,742,56,P.ink)});
 for(let i=0;i<10;i++)up(e+i*.07,()=>rr(90+i*84,1390,74,96,8,P.acc),.25);up(e+.5,()=>tx('10 hours, every day',90,1560,62,P.at))}},
{t:t2,d:[1,0],f(){const s=c(2,"one driver's"),y=c(2,"It's like"),k=c(2,'At $35'),m=c(2,"that's $87,500"),al=c(2,'in wages');
 up(t2,()=>{for(let i=0;i<10;i++)rr(90+i*84,470,74,96,8,P.acc)});up(s,()=>{ln(90,600,920,600,P.ink,5,A(s,.7));tx('one full shift',90,665,56,P.ink);fig(860,470,.55,P.ink,P.mid)});
 road(1200);up(y,()=>{for(let i=0;i<12;i++)ln(80+i*80,900,80+i*80,1200,P.mut,6);ln(60,940,1000,940,P.mut,6);ln(60,1100,1000,1100,P.mut,6)});
 chip('$35 an hour',90,1275,k);up(m,()=>{tx('$'+num(87500,m,.9),90,1520,190,P.at);});up(al,()=>tx('a year, in wages',100,1585,44,P.mut))}},
{t:t3,d:[0,1],f(){const n=c(3,"there's no"),w=c(3,'called waiting.'),i1=c(3,'inside driver'),e=c(3,'every truck');up(t3,()=>{rr(90,420,830,640,18,P.card);tx('P&L',130,500,50,P.mut)});const L=['Fuel','Driver wages','Repairs','Insurance'];
 L.forEach((l,i)=>up(t3+.15+i*.14,()=>{const y=530+i*100,hi=i==1?A(i1):0;rr(120,y,770,82,10,P.bg);if(hi){rr(120,y,770,82,10,null,P.at,6*hi);}tx(l,150,y+55,42,P.ink);if(i==1&&hi){rr(500,y+18,360,46,6,P.dim);rr(500+360*(1-.1*hi),y+18,36*hi,46,4,P.acc)}else{rr(680,y+28,180*(.9-.15*i),26,6,P.dim)}}));
 const sc=(T-n)/1.1;if(sc>0&&sc<1)rr(110,520+sc*400,790,10,5,P.acc);
 up(w,()=>{g.save();g.setLineDash([14,12]);rr(120,940,770,90,10,null,P.mut,5);g.restore();tx('Waiting',150,998,42,P.mut);tx('no such line',860,998,38,P.mut,{al:'right'})});
 road(1480);for(let i=0;i<3;i++)up(e+i*.15,()=>truck(230+i*290+Math.sin(T*2+i)*14,1200,.3,{mv:1,ribs:0,c:P.mid,k:P.dim}))}},
{t:t4,d:[-1,0],f(){const a=[c(4,'Truck in.'),c(4,'Loading starts.'),c(4,'Truck out.')],w=c(4,'Write down'),lk=c(4,'Now look'),q=[c(4,'finds the'),c(4,'pulls the'),c(4,'looks for')],nn=c(4,'None of');
 if(T<a[2]+.3)[130,450,880].forEach((x,i)=>up(t4+.15+i*.12,()=>ci(x,520,22,P.bg,P.dim,8)));up(t4+.1,()=>ln(130,520,880,520,P.dim,10,A(w,.6)));ln(130,520,450,520,P.at,14,A(a[1],.5));if(T>lk)up(lk,()=>{const q=(T*.55)%1;ci(130+320*q,520,17,P.acc,P.at,5)});[['10:00','Truck in'],['10:20','Loading'],['10:50','Out']].forEach((s,i)=>up(a[i],()=>{const x=[130,450,880][i];ci(x,520,22,P.bg,i<2?P.at:P.ink,8);tx(s[0],x,465,58,P.ink,{al:i==2?'right':i?'center':'left'});tx(s[1],x,600,38,P.mut,{al:i==2?'right':i?'center':'left'})}));
 [['Find the paperwork',5],['Pull the order',10],['Find a forklift',5]].forEach((s,i)=>up(q[i],()=>{const y=700+i*112;tx(s[0],90,y+52,44,P.ink);rr(520,y,26*s[1]*A(q[i],.6),74,8,i==1?P.acc:P.mid);tx(s[1]+' min',920,y+52,44,P.ink,{al:'right',a:s[1]==10?1:1});const k=A(nn+i*.15);if(k){ci(60,y+37,20*k,P.acc)}}));
 road(1440)}},
{t:t5,d:[0,1],f(){const o=c(5,'chopping'),s=c(5,'after you'),b=t5b,n=c(5,'have the'),bf=c(5,'before this');const z=1-A(b-.1,.4);
 lay(z*A(t5),()=>{rr(130,960,820,26,8,P.ink);rr(200,986,24,200,4,P.ink);rr(850,986,24,200,4,P.ink);ci(330,945,90,P.card,P.ink,6);up(o,()=>{rr(560,925,320,34,8,P.mid);ci(660,890,46,P.acc);ci(660,890,28,null,P.mid,5);ci(660,890,12,null,P.mid,5);const k=Math.abs(Math.sin(T*9));g.save();g.translate(760,900-k*70);rr(-70,-40,150,62,6,P.ink);rr(80,-34,80,26,10,P.dim);g.restore()});up(t5+.1,()=>{fig(330,862,1.2,P.ink,P.mid)})});
 lay(A(b)*(1-A(n,.35)*.7),()=>{truck(330,720,.62,{c:P.dim,k:P.mut,ribs:0});tx('+1',620,690,150,P.mut)});ln(80,760,640,500,P.at,14,A(n,.4)*(1-A(t6-.3,.2)));
 up(n,()=>{ware(30,1290);});road(1290);for(let i=0;i<6;i++)up(n+.15+i*.12,()=>{const x=330+(i%2)*92,y=1290-84-Math.floor(i/2)*84;rr(x,y,80,78,6,P.acc);ln(x+8,y+39,x+72,y+39,P.mid,4)},.3);up(n+.5,()=>tx('Staged first',475,990,52,P.ink))}},
{t:t6,d:[1,0],f(){const a=c(6,'$129,000'),b=c(6,'$34,000'),d=c(6,'Your drivers'),k=c(6,'Ask them');const z=1-A(t6b-.1,.4)*1;
 for(let i=0;i<4;i++)lay(A(t6+i*.1)*(1-A(a-.1,.3)),()=>truck(190+i*235,760,.33,{ribs:0,mv:1}));
 lay(z,()=>{up(a,()=>{const h=500*A(a,.8);rr(90,1060-h,390,h,10,P.acc);tx('$'+num(129000,a,.8),90,1060-h-30,92,P.at);tx('found, a year',90,1120,42,P.mut)});up(b,()=>{const h=500*34/129*A(b,.6);rr(540,1060-h,390,h,10,P.mid);tx('$'+num(34000,b,.6),540,1060-h-30,92,P.ink);tx('to fix, a year',540,1120,42,P.mut)})});
 lay(A(t6b+.1)*(1-A(d-.1,.2)),()=>{rr(440,690,270,130,50,P.card,P.at,6);for(let i=0;i<3;i++)ci(510+i*65,755-Math.max(0,Math.sin(T*7-i))*16,14,P.at)});
 up(d,()=>{rr(170,480,740,330,40,P.card,P.at,6);g.fillStyle=P.card;g.beginPath();g.moveTo(570,806);g.lineTo(625,940);g.lineTo(670,806);g.fill();tx('20 minutes.',540,630,104,P.at,{al:'center'});tx('Every load.',540,735,74,P.ink,{al:'center'})});up(k,()=>{fig(900,1330,1.25,P.ink,P.mid)});road(mix(1440,1332,A(t6b-.2,.6)))}},
{t:t7,d:[0,1],f(){const w=c(7,'wait for'),nv=c(7,'Never the');road(1010);for(let i=0;i<9;i++)up(t7+i*.06,()=>{const x=90+(i%3)*92,y=1010-84-Math.floor(i/3)*84;rr(x,y,80,78,6,P.acc);ln(x+8,y+39,x+72,y+39,P.mid,4)},.3);up(nv,()=>{ci(220,620,74,P.card,P.ink,8);arc(220,620,46,0,.002+0*T,P.at,34);tx('0 min',340,645,84,P.at)})}}];
const K={a:[[0,740,1220,.52]],b:[[0,650,1290,.62]],c:[[0,400,1200,1.05]]}[v].concat([[t1-.05,1130,1290,1.02],[c(1,'A truck')+.3,610,1290,1.02],[t2,470,1200,1.05],[t3,470,1480,.85],[t4,470,1440,1.02],[c(4,'None of'),800,1440,.5],[t5,560,1480,.8],[c(5,'have the'),1090,1290,.9],[c(5,'before this'),800,1290,.9],[t6,520,1440,1.0],[t6b,430,1332,1.2],[t7,1110,1010,1.05],[c(7,'wait for'),700,1010,1.05]]);
return()=>{stations(S);const[x,y,s]=hk(K);const oP=c(0,v=='a'?'One of':(v=='b'?'Before you':'$87,500'));let col={};
 if(v=='a'&&T<t1-.3){const p=A(oP,.5);const zx=1+.5*p;const x2=mix(x,640,io(p)),y2=mix(y,1520,p);truck(T<.6?mix(1500,x,A(.5,.5)):x2,y2,s*zx,{mv:T<oP,c:p>.4?P.mut:P.acc,k:p>.4?P.dim:P.mid});if(p>.4)up(oP+.4,()=>tx('parked',640,1275,64,P.ink,{al:'center'}))}
 else truck(x,y,s,{mv:(T>t1-.4&&T<t1+1.1)||(T>t3&&T<t4-.2)||(T>c(4,'None of')-.3&&T<t5)||(T>c(5,'before this')-.3&&T<c(5,'before this')+.8)||(T>t7-.3&&T<c(7,'wait for')+.8)||(v=='b'&&T<.8),face:T>t6b-.3&&T<t7-.3});
 door(7,'DOCK',"and we'll send you the playbook.",td)}};
