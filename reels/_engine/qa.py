import subprocess,json,glob,re,os
from concurrent.futures import ThreadPoolExecutor as T
def go(f):
    s=os.path.basename(f)[:-4]
    p=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f],capture_output=True,text=True).stdout)
    v=next(x for x in p['streams'] if x['codec_type']=='video');a=[x['codec_name'] for x in p['streams'] if x['codec_type']=='audio']
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-vf','crop=1080:1600:0:230,scale=270:-1,freezedetect=n=0.0004:d=1.5,blackdetect=d=0.1','-an','-f','null','-'],capture_output=True,text=True).stderr
    fr=list(zip(re.findall(r'freeze_start: ([\d.]+)',r),re.findall(r'freeze_duration: ([\d.]+)',r)))
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vf','fps=1/2,scale=200:-1,tile=14x3:padding=3','-frames:v','1',f'qa/{s}.png'])
    d=dict(size=f"{v['width']}x{v['height']}",fps=v['r_frame_rate'],codec=v['codec_name'],pix=v['pix_fmt'],audio=a,seconds=round(float(p['format']['duration']),1),mb=round(int(p['format']['size'])/1e6,1),black='black_start' in r,still=fr)
    return s,d
with T(2) as ex: R=dict(ex.map(go,sorted(glob.glob('out/*.mp4'))))
json.dump(R,open('qa/qa.json','w'),indent=1)
for k,d in R.items(): print(k,d)
