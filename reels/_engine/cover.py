import sys,base64
from film import page,prep
from playwright.sync_api import sync_playwright
from PIL import Image
JS={'r005-answers-in-the-pnl-a':"""()=>{T=1;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle=P.bg;g.fillRect(0,0,W,H);g.strokeStyle=P.grid;g.lineWidth=2;for(let a=0;a<W;a+=90){g.beginPath();g.moveTo(a,0);g.lineTo(a,H);g.stroke()}for(let b=30;b<H;b+=90){g.beginPath();g.moveTo(0,b);g.lineTo(W,b);g.stroke()}
g.font='700 64px SG';g.letterSpacing='0px';const w=g.measureText('OPERATOR MATH: P&L').width;rr(80,330,w+72,112,16,P.acc);tx('OPERATOR MATH: P&L',116,409,64,P.on,{w:700,ls:0});
tx('One machine wasting',80,580,92,P.ink,{w:700});tx('$32,000',74,815,252,P.acc,{w:700});tx('a year your P&L',80,950,100,P.ink,{w:600});tx("doesn't show.",80,1060,100,P.ink,{w:600});
g.save();g.translate(285,1590);g.scale(1.75,1.75);rr(-110,-150,220,150,10,P.card,P.acc,6);rr(-80,-205,120,60,8,P.mid);rr(-70,-120,90,60,6,P.bg);ci(65,-90,20,P.acc);rr(-130,-10,260,18,4,P.ink);rr(-45,-138,50,24,4,P.ink);g.restore();
watch(765,1420,185,{hand:3.95,rot:.06,draw:r=>{arc(0,0,r*.58,0,.333,'#fff',r*.34);arc(0,0,r*.58,.34,.995,P.acc,r*.34)}});return cv.toDataURL('image/jpeg',.95).slice(23)}"""}
k=sys.argv[1]
with sync_playwright() as pw:
    b,p=page(pw);prep(p,k);open('cover.jpg','wb').write(base64.b64decode(p.evaluate(JS[k])))
im=Image.open('cover.jpg');g=im.crop((0,240,1080,1680));S=Image.new('RGB',(540+30+330,960),'#fff');S.paste(im.resize((540,960)),(0,0));S.paste(g.resize((330,440)),(570,0));S.paste(g.resize((124,165)),(570,470));S.save('full.png')
