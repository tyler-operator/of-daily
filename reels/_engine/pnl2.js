TOP.pnl2=v=>{
const c=C,t1=c(1,'The P&L'),tp=c(1,"There's profit"),t2=c(2,'So go'),t3=c(3,"Here's the"),t4=c(4,'You pay'),t5=c(5,'Seems obvious.'),t6=c(6,"Here's the"),t7=c(7,'We did'),t8=c(8,"Here's my"),t8b=c(8,'The P&L'),td=c(9,'Comment');
const mach=(x,y,s,o={})=>{g.save();g.translate(x,y);g.scale(s,s);rr(-110,-150,220,150,10,o.f||P.card,o.s,8);rr(-80,-205,120,60,8,o.h||P.mid);rr(-70,-120,90,60,6,P.bg);ci(65,-90,20,o.l||P.dim);rr(-130,-10,260,18,4,P.ink);const k=o.run?Math.abs(Math.sin(T*6)):0;rr(-45,-150+k*18,50,24,4,P.ink);g.restore()};
const arrow=(x,y,h,col,w,p)=>{ln(x,y+h,x,y,col,w,p);ln(x-h*.32,y+h*.34,x,y,col,w,A(0)*p);ln(x+h*.32,y+h*.34,x,y,col,w,p)};
const plate=(x,y,r,full)=>{ci(x,y,r,P.ink);ci(x,y,r*.74,P.card);lay(full,()=>{ci(x-r*.25,y-r*.08,r*.24,P.mid);ci(x+r*.2,y+r*.16,r*.3,P.acc);rr(x-r*.1,y-r*.5,r*.42,r*.22,10,P.mut)})};
const tick=(x,y,r)=>{ci(x,y,r,P.acc);ln(x-r*.44,y,x-r*.1,y+r*.38,P.on,r*.22);ln(x-r*.1,y+r*.38,x+r*.5,y-r*.36,P.on,r*.22)};
const S=[{t:0,d:[0,0],f(){const gd=c(0,'a good'),i0=c(0,"It isn't"),m=c(0,'one machine'),k=c(0,'$32,000');
 up(.02,()=>{rr(90,370,830,400,18,P.card);tx('P&L',125,440,48,P.mut)},.25);[.3,.42,.5,.62,.95].forEach((h,i)=>up(.12+i*.1,()=>rr(150+i*145,740-h*240*A(.12+i*.1,.5),100,h*240*A(.12+i*.1,.5),8,i==4&&T>gd-.1?P.acc:P.dim)));if(T>gd)lay(A(gd),()=>tick(850,440,42+5*Math.sin(T*5)));
 for(let i=0;i<4;i++)up(i0+i*.1,()=>{const hot=i==2&&T>m;mach(170+i*225,1240,.82,{run:1,l:hot?P.acc:P.dim,s:hot?P.acc:null,h:hot?P.acc:P.mid})});
 up(k,()=>{tx('-$'+num(32000,k,.7),90,950,150,P.at);tx('a year',760,950,56,P.ink);ln(620,985,620,1050,P.at,9,A(k+.3))})}},
{t:t1,d:[1,0],f(){const n=c(1,'the number.'),d=c(1,"It doesn't"),q=c(1,'you ate.'),f=c(1,'finance can\'t');const z=1-A(tp-.1,.4);
 lay(z,()=>{rr(170,1470,680,90,26,P.mid);rr(190,1545,640,22,10,P.ink);up(t1+.1,()=>{rr(240,390,540,210,26,P.card,P.ink,9);if(T<n-.1){tx(String(100+Math.floor(T*37)%900),510,545,130,P.mut,{al:'center',w:600})}else{tx('$',430,548,150,P.at,{al:'center',w:600});arrow(600,435,120,P.at,18,A(n,.4))}});
 up(d,()=>{[260,510,760].forEach((x,i)=>{up(d+i*.15,()=>{plate(x,790,95,0);tx('?',x,790+42+(T>q?Math.sin(T*7+i)*8:0),120,P.at,{al:'center',w:600})})})})});
 up(tp,()=>{for(let i=0;i<5;i++){const p=A(tp+.35+i*.14,.5),y=430+i*118;rr(90,y,200,90,10,P.acc);tx('$',190,y+68,64,P.on,{al:'center',w:600});rr(90+190*p,y,830-190*p,90,10,P.card);rr(120+190*p,y+33,[260,330,220,300,250][i],24,8,P.dim);rr(770,y+33,120,24,8,P.dim)}});
 up(f,()=>{fig(800,1330,1.5,P.ink,P.mid);tx('?',900,1150,120,P.at,{al:'center',w:600})})}},
{t:t2,d:[0,1],f(){const dy=c(2,'a day.'),e=c(2,'Time every');up(t2+.15,()=>mach(690,1380,1.5,{run:1,l:P.acc}));up(t2+.3,()=>fig(300,1380,1.45,P.ink,P.mid));
 up(dy,()=>{tx('1 day',620,620,130,P.at);tx('1 station',624,700,56,P.ink)});for(let i=0;i<7;i++)up(e+i*.09,()=>{const on=T>e+.35+i*.11;rr(100+i*119,920,100,70,12,on?P.acc:P.card);tx(String(i+1),150+i*119,970,42,on?P.on:P.mut,{al:'center',w:600})})}},
{t:t3,d:[1,0],f(){const n=c(3,'21 minutes.'),a=c(3,'Seven minutes'),o=c(3,'The other');up(n,()=>{tx('21 minutes',510,1240,104,P.ink,{al:'center'});lay(1-A(a-.1,.3),()=>tx('one cycle',510,1310,48,P.mut,{al:'center'}))});
 up(a,()=>tx('7 add value',95,1370,66,T>o?P.ink:P.at));up(o,()=>tx("14 don't",925,1370,66,P.at,{al:'right'}));[['Jams','jams,',95],['Waiting','waiting',250],['Moving things','moving things',455]].forEach(q=>chip(q[0],q[2],1430,c(3,q[1])))}},
{t:t4,d:[0,1],f(){const e=c(4,'eight hours.'),b=c(4,'Take out'),h=c(4,'seven hours'),cy=c(4,'20 cycles.'),r=c(4,'Two hours');
 for(let i=0;i<8;i++)up(t4+.1+i*.09,()=>{const off=i==7&&T>b;rr(90+i*104,390,92,150,12,off?null:(T>h?P.mid:P.dim),off?P.dim:null,6);tx(off?'':String(i+1),136+i*104,485,56,P.ink,{al:'center'});});if(T>b)up(b,()=>tx('break',864,480,30,P.mut,{al:'center'}));
 up(t4+.9,()=>tx(T>h?'7 hours on the floor':'8 hours paid',90,620,60,T>h?P.at:P.ink));
 for(let i=0;i<20;i++)up(cy+i*.035,()=>{const X=131+(i%10)*84,Y=730+Math.floor(i/10)*92;ci(X,Y,36,P.dim);if(T>r+i*.04)arc(X,Y,18,0,A(r+i*.04,.3)/3,P.acc,36)});up(cy,()=>tx('20 cycles',90,935,56,P.ink));
 up(r,()=>{tx('2 h 20 min',90,1120,140,P.at);tx('of real work',95,1195,54,P.ink)})}},
{t:t5,d:[-1,0],f(){const m=c(5,'most days'),q=c(5,'Did the'),d=c(5,'It did.'),n=c(5,'So nobody');
 up(m,()=>{rr(90,400,830,230,40,T>q?P.card:null,P.at,7);g.fillStyle=P.at;g.beginPath();g.moveTo(230,630);g.lineTo(310,630);g.lineTo(240,700);g.fill();if(T<q)for(let i=0;i<3;i++)ci(430+i*80,515-Math.max(0,Math.sin(T*7-i))*20,18,P.at);else{tx('Did the order',505,500,74,P.ink,{al:'center'});tx('get out today?',505,588,74,P.at,{al:'center'})}});
 const go=io((T-q)/1.6)*55+io((T-d)/1.6)*55;lay(1-.5*A(n),()=>{truck(590+go,950,.85,{mv:T>q,c:P.mid,k:P.dim});for(let i=0;i<3;i++)fig(120+i*70,950,.75,P.ink,P.dim)});up(d,()=>tick(850,760,58));
 up(t5+.2,()=>{const on=T>n;mach(250,1450,1.25,{run:1,l:on?P.acc:P.dim,s:on?P.acc:null,h:P.mid});if(on)for(let i=0;i<6;i++){const p=((T-n)*.55+i/6)%1;tx('$',400+p*150,1330-Math.sin(p*3.14)*110+p*110,62,P.at,{a:1-p,w:600})}})}},
{t:t6,d:[0,1],f(){const tw=c(6,'the two'),j=c(6,'Six minutes'),f=c(6,'Five minutes'),e11=c(6,"That's 11"),x20=c(6,'20 times'),h=c(6,'$35 an'),k=c(6,'$32,000'),e=c(6,'Across eight'),e2=c(6,'$256,000.');const z=1-A(e11-.1,.4);
 lay(z,()=>[['Adds value',7,0],['Clear a jam',6,j],['Wait for forklift',5,f],['Move things',3,0]].forEach((s,i)=>up(t6+.1+i*.12,()=>{const y=420+i*150,hot=s[2]&&T>tw;tx(s[0],90,y+62,44,T>tw&&!hot?P.mut:P.ink);rr(450,y,s[1]*52,96,10,hot?P.acc:P.dim);if(s[2]&&T>s[2])up(s[2],()=>tx(s[1]+' min',466+s[1]*52,y+64,50,P.at,{w:600}))})));
 lay(1-z,()=>{lay(1-A(k-.1,.35),()=>{up(e11,()=>tx('11 min',90,560,190,P.at));up(x20,()=>{for(let i=0;i<20;i++)up(x20+i*.03,()=>ci(120+(i%10)*84,690+Math.floor(i/10)*84,32,P.acc));tx('20 times a day',90,880,60,P.ink)});chip('$35 an hour',90,930,h)});
 up(k,()=>{lay(1-A(e2,.3),()=>{tx('$'+num(32000,k,.7),90,560,190,P.at);tx('a year, one station',95,645,56,P.ink)})});
 const o1=c(6,'From one');lay(1-A(e-.1,.3),()=>up(o1,()=>mach(510,1010,1.25,{run:1,l:P.acc,s:P.acc})));
 for(let i=0;i<8;i++)up(e+i*.13,()=>{const X=190+(i%4)*215,Y=920+Math.floor(i/4)*235;mach(X,Y,.78,{run:1,l:P.acc});tx('$32K',X,Y+48,38,P.at,{al:'center',w:600})},.3);
 lay(A(e2),()=>{rr(80,400,850,250,18,P.acc);tx('$'+num(256000,e2,.8),115,560,180,P.on);tx('a year',120,625,50,P.on)})})}},
{t:t7,d:[1,0],f(){const a=c(7,'Machines were'),b=c(7,'We got');up(t7,()=>{for(let i=0;i<100;i++){const on=i<10&&!(i>=1&&T>b+(10-i)*.07)&&T>a;rr(90+(i%10)*83,400+Math.floor(i/10)*62,74,53,8,on?P.acc:P.dim)}});
 up(a,()=>{tx(T>b+.6?'1.1%':'10%',90,1190,190,T>b+.6?P.at:P.ink);tx('of the time, stopped',95,1265,50,P.mut)})}},
{t:t8,d:[0,1],f(){const s=c(8,'You don\'t'),d=c(8,'one day'),n=c(8,'the number.'),f=c(8,'The shop'),a=c(8,'you ate.');const z=1-A(t8b-.1,.4),X=A(d,.4);
 lay(z,()=>{lay(1-X,()=>up(t8+.15,()=>{rr(260,480,500,310,18,P.ink);rr(284,504,452,262,8,P.card);for(let i=0;i<4;i++)rr(320,545+i*50,(120+60*i+((T*160+i*90)%160)),22,6,P.dim);rr(200,796,620,34,10,P.ink);ln(250,850,770,440,P.at,16,A(s+.5))}));up(d,()=>{tx('1 day',510,600,190,P.at,{al:'center'});tx('and a stopwatch',510,700,64,P.ink,{al:'center'})})});
 up(t8b,()=>{rr(90,390,370,440,18,P.card);tx('P&L',120,460,48,P.mut);if(T>n){tx('$',205,700,170,P.at,{al:'center',w:600});arrow(350,570,140,P.at,20,A(n,.4))}else for(let i=0;i<3;i++)rr(120,520+i*80,310,50,8,P.dim)});
 up(f,()=>{rr(500,390,420,440,18,P.card);lay(1-A(a-.1,.3),()=>mach(710,800,1.15,{run:1,l:P.acc,f:P.dim}))});up(a,()=>{plate(710,610,170,1)})}}];
const K=[[0,510,1440,112],[t1,510,1240,195],[tp,400,1350,190],[t2,300,640,175],[t3,510,740,330],[t4,740,1410,140],[t5,740,1400,150],[t6,510,1340,185],[c(6,'Across eight'),510,1420,118],[t7,740,1410,145],[t8,510,1290,210],[c(8,'one day'),510,1195,300],[t8b,510,985,118]];
const n21=c(3,'21 minutes.'),sv=c(3,'Seven minutes'),ot=c(3,'The other'),d1=c(8,'one day');
const dial=r=>{let a=0;const q=r*.58,w=r*.34;[[7,0],[6,c(3,'jams,')],[5,c(3,'waiting')],[3,c(3,'moving things')]].forEach((s,i)=>{const L=s[0]/21,p=cl((T-n21-i*.3)/.35);let col=P.mid;if(!i)col=T>sv&&T<ot?P.acc:(T>=ot?'#fff':P.mid);else if(T>sv&&T<s[1])col=P.dim;else if(T>=s[1])col=P.acc;if(i&&T<sv)col=P.mid;arc(0,0,q,a+.004,a+.004+(L-.008)*p,col,w);a+=L})};
return()=>{stations(S);const[x,y,r]=hk(K),on=T>n21-.1&&T<t4-.05;watch(x,y,r,{hand:on?Math.min(1,(T-n21)/1.8)*6.283:undefined,rot:Math.sin(T*2.2)*.04,draw:on?dial:(T>d1&&T<t8b-.1?q=>arc(0,0,q*.6,0,A(d1,1.4),P.acc,q*.3):null)});door(9,'FLOOR',"and we'll send you the real numbers.",td)}};
