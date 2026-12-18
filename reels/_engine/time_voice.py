# python3 time_voice.py <slug> <mp3>: writes vo.mp3 + words.json timed to the script
import sys,json,re,subprocess,shutil
from align import run
from film import folder,R
k,mp3=sys.argv[1:];S=json.load(open('say.json'));W=' '.join(R[k]['beats']).split()
sp=[re.findall(r"[a-z']+",(S.get(w) or w).lower()) for w in W]
r=run(mp3,' '.join(x for s in sp for x in s));n=sum(map(len,sp));assert len(r)==n,(len(r),n)
o=[];i=0
for w,s in zip(W,sp):o.append([w,r[i][1],r[i+len(s)-1][2]]);i+=len(s)
d=folder(k);shutil.copy(mp3,d+'/vo.mp3');json.dump(o,open(d+'/words.json','w'));print(k,len(o),'words, last ends',o[-1][2],'longest',max((b[2]-b[1],b[0]) for b in o))
