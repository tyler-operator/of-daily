import sys,json,re,subprocess
from pocketsphinx import Decoder,get_model_path
def run(wav,text):
    pcm=subprocess.run(['ffmpeg','-v','error','-i',wav,'-ar','16000','-ac','1','-f','s16le','-'],capture_output=True).stdout
    d=Decoder(lm=None,samprate=16000,loglevel='FATAL')
    ws=re.findall(r"[a-z']+",text.lower());miss=[w for w in set(ws) if d.lookup_word(w) is None];print('not in dictionary',miss)
    d.set_align_text(' '.join(w for w in ws if w not in miss));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
    return [(s.word,s.start_frame/100,s.end_frame/100) for s in d.seg() if s.word[0] not in '<[(']
if __name__=='__main__':
    t="You run ten trucks. One of them is parked all day. And nobody in the building has noticed. Here's how."
    subprocess.run(['espeak-ng','-w','t.wav',t]);r=run('t.wav',t);print(len(r),r)
