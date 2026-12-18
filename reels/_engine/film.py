import sys,json,base64,subprocess,os
from scripts import R,words
from playwright.sync_api import sync_playwright
# python film.py sheet|film <slug filter>. Fonts: npm i @fontsource/space-grotesk, then FONTS=<node_modules/@fontsource/>
# Voice: reels/<slug>/vo.mp3 + words.json (from voice.yml) are picked up when present and drive every cue.
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE)
REELS=os.environ.get('REELS','/home/claude/of-daily/reels')
F=os.environ.get('FONTS','/home/claude/build/node_modules/@fontsource/')
def folder(k):return os.path.join(REELS,k[:-2] if k.endswith('-a') else k)
def voiced(k):
    d=folder(k);m,j=os.path.join(d,'vo.mp3'),os.path.join(d,'words.json')
    if not(os.path.exists(m) and os.path.exists(j)):return None,None
    v=json.load(open(j));bi=[i for i,b in enumerate(R[k]['beats']) for _ in b.split()]
    if len(v)!=len(bi):sys.exit(f'{k}: voice has {len(v)} words, script has {len(bi)}')
    return m,[[b,x[1],x[2],i] for b,x,i in zip(' '.join(R[k]['beats']).split(),v,bi)]
def b64(p):return base64.b64encode(open(p,'rb').read()).decode()
css=''.join(f"@font-face{{font-family:SG;font-weight:{w};src:url(data:font/woff2;base64,{b64(F+f'space-grotesk/files/space-grotesk-latin-{w}-normal.woff2')})}}" for w in(400,500,600,700))
html=f"<meta charset=utf8><style>{css}body{{margin:0}}</style><canvas id=c width=1080 height=1920></canvas><span style='font:400 9px SG'>a</span><span style='font:500 9px SG'>a</span><span style='font:600 9px SG'>a</span><span style='font:700 9px SG'>a</span><script>{open('lib.js').read()}"+''.join(open(f).read() for f in('load.js','pnl.js','pnl2.js','robo.js') if os.path.exists(f))+"</script>"
def page(pw):
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');p=b.new_page();p.on('pageerror',lambda e:print('ERR',e));p.set_content(html);p.evaluate('document.fonts.ready');p.wait_for_timeout(300);return b,p
def prep(p,k):
    r=R[k];w,tot=words(r);d=dict(r,words=w,slug=k)
    m,v=voiced(k)
    if v:d['words']=w=v;tot=w[-1][2]+1.6
    p.evaluate("async([d,l])=>{const i=new Image();i.src='data:image/png;base64,'+l;await i.decode();setup(d,i)}",[d,b64('logo.png')]);return w,tot
if __name__=='__main__':
    mode=sys.argv[1];ks=[k for k in R if any(a in k for a in sys.argv[2:])]
    with sync_playwright() as pw:
        b,p=page(pw)
        for k in ks:
            w,tot=prep(p,k)
            if mode=='sheet':
                from PIL import Image;import io
                n=24;ts=[tot*(i+.5)/n for i in range(n)];S=Image.new('RGB',(8*272,3*482),'#888')
                for i,t in enumerate(ts):
                    im=Image.open(io.BytesIO(base64.b64decode(p.evaluate("t=>{draw(t);return cv.toDataURL('image/jpeg',.9).slice(23)}",t)))).resize((270,480));S.paste(im,((i%8)*272,(i//8)*482))
                S.save(f'sheet_{k}.jpg',quality=88);print(k,round(tot,1))
            else:
                os.makedirs('out',exist_ok=True);n=int(tot*30);vo=voiced(k)[0];au=['-i',vo] if vo else ['-f','lavfi','-i','anullsrc=r=48000:cl=stereo'];af=['-af','loudnorm=I=-12.9:TP=-1.5:LRA=11,apad','-ar','48000','-ac','2'] if vo else []
                ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-',*au,*af,'-c:v','libx264','-preset','fast','-crf','22.5','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'out/{k}.mp4'],stdin=subprocess.PIPE)
                for a in range(0,n,15):
                    for s in p.evaluate('([a,n])=>batch(a,n,30)',[a,min(15,n-a)]):ff.stdin.write(base64.b64decode(s))
                ff.stdin.close();ff.wait();print(k,round(tot,1),os.path.getsize(f'out/{k}.mp4')//1000,'KB',flush=True)
        b.close()
