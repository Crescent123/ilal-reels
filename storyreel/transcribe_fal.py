# fal.ai Whisper transcription (27 Dec, Hilal: move off OpenAI). usage: transcribe_fal.py audio_file out.json
# Writes the same tr.json shape the makers use: {"text", "segments":[{"start","end","text"}]} + <out>_segments.txt
import json,os,sys,time,urllib.request,subprocess,base64
IN,OUT=sys.argv[1],sys.argv[2]; K=os.environ['FAL_KEY'].strip()
H={'Authorization':'Key '+K}
def rq(u,d=None,m=None,h=None,raw=None):
    hh=dict(H,**(h or {}))
    body=raw if raw is not None else (json.dumps(d).encode() if d is not None else None)
    if d is not None: hh['Content-Type']='application/json'
    r=urllib.request.Request(u,data=body,headers=hh,method=m or ('POST' if body is not None else 'GET'))
    with urllib.request.urlopen(r,timeout=300) as f: t=f.read()
    return json.loads(t) if t else {}
small=OUT[:-5]+'_fal.mp3'
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',IN,'-vn','-ac','1','-ar','16000','-b:a','32k',small],check=True)
data=open(small,'rb').read()
url=None
try:
    s=rq('https://rest.alpha.fal.ai/storage/upload/initiate?storage_type=fal-cdn-v3',{'content_type':'audio/mpeg','file_name':'a.mp3'})
    r=urllib.request.Request(s['upload_url'],data=data,headers={'Content-Type':'audio/mpeg'},method='PUT'); urllib.request.urlopen(r,timeout=300).read()
    url=s['file_url']
except Exception as e:
    print('upload failed, using data URI:',str(e)[:200],file=sys.stderr)
    url='data:audio/mpeg;base64,'+base64.b64encode(data).decode()
M='fal-ai/whisper'
q=rq('https://queue.fal.run/'+M,{'audio_url':url,'task':'transcribe','language':'ar','chunk_level':'segment','version':'3'})
for i in range(400):
    time.sleep(3); st=rq(q['status_url'])
    if st.get('status')=='COMPLETED': break
else: sys.exit('fal whisper timeout')
r=rq(q['response_url'])
segs=[]
for c in r.get('chunks') or []:
    ts=c.get('timestamp') or [None,None]
    if ts[0] is None: continue
    e=ts[1] if ts[1] is not None else ts[0]+3
    segs.append({'start':float(ts[0]),'end':float(e),'text':' '+c.get('text','').strip()})
if not segs: sys.exit('fal whisper: no segments '+json.dumps(r)[:300])
json.dump({'task':'transcribe','language':'arabic','provider':'fal','text':r.get('text',''),'segments':segs},open(OUT,'w'),ensure_ascii=False)
with open(OUT[:-5]+'_segments.txt','w') as f:
    for s in segs: f.write(f"{s['start']:7.2f}-{s['end']:7.2f} {s['text']}\n")
print('segments:',OUT[:-5]+'_segments.txt')
