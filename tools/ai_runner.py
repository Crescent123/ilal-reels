"""Runs one AI job inside GitHub Actions. python3 tools/ai_runner.py ai/jobs/<stamp>.json <outdir>
Job types:
 {"type":"transcribe","url":"https://...m4a"}            -> tr.json, tr_segments.txt
 {"type":"images","chars":{...},"scenes":[{"name":"n1.png","chars":[..],"scene":"..."}]} -> <name>.png ...
Writes <outdir>/done.txt at the end: empty when everything worked, else the errors."""
import json, sys, os, subprocess, urllib.request, tempfile
J=json.load(open(sys.argv[1])); O=sys.argv[2]; os.makedirs(O,exist_ok=True); errs=[]
R=os.path.dirname(os.path.abspath(__file__))+'/..'
if J['type']=='transcribe':
    a=tempfile.mktemp(suffix='.m4a')
    for i in range(3):
        try: urllib.request.urlretrieve(J['url'],a); break
        except Exception as e: err=str(e)
    else: errs.append('download failed: '+err)
    if not errs and J.get('keep_audio'):
        import shutil; shutil.copy(a,O+'/audio'+os.path.splitext(J['url'].split('?')[0])[1])
    if not errs:
        r=subprocess.run(['bash',R+'/storyreel/transcribe.sh',a,O+'/tr.json'],capture_output=True,text=True)
        if r.returncode or not os.path.exists(O+'/tr_segments.txt'): errs.append('transcribe failed: '+(r.stderr or r.stdout)[-400:])
elif J['type']=='images':
    sc={"chars":J['chars'],"quality":J.get('quality','medium'),"provider":J.get('provider',''),"scenes":[{"out":O+'/'+s['name'],"chars":s['chars'],"scene":s['scene']} for s in J['scenes']]}
    f=tempfile.mktemp(suffix='.json'); json.dump(sc,open(f,'w'))
    r=subprocess.run(['python3',R+'/storyreel/gen_images.py',f],capture_output=True,text=True)
    errs+=[l for l in r.stdout.splitlines() if ' ERR ' in l]
    if r.returncode: errs.append(r.stderr[-400:])
elif J['type']=='raw_image':
    # one image from a full prompt, no reel style added (e.g. YouTube thumbnails)
    import base64
    K=os.environ['OPENAI_API_KEY'].strip()
    b=json.dumps({"model":J.get('model','gpt-image-2'),"prompt":J['prompt'],"size":J.get('size','1536x1024'),"quality":J.get('quality','high'),"n":1}).encode()
    try:
        q=urllib.request.Request("https://api.openai.com/v1/images/generations",data=b,headers={"Authorization":"Bearer "+K,"Content-Type":"application/json"})
        r=json.load(urllib.request.urlopen(q,timeout=400)); open(O+'/'+J.get('name','image.png'),'wb').write(base64.b64decode(r['data'][0]['b64_json']))
    except urllib.error.HTTPError as e: errs.append('ERR '+e.read().decode()[:300].replace(K,'[key]'))
    except Exception as e: errs.append('ERR '+str(e).replace(K,'[key]'))
elif J['type']=='edit_image':
    # one image from a prompt + reference photos (repo paths), via /v1/images/edits
    # {"type":"edit_image","model":"...","prompt":"...","images":["ai/ref/x/a.jpg",...],"size":"2560x1440","quality":"high","name":"x.png","extra":{...}}
    import base64, uuid, mimetypes
    K=os.environ['OPENAI_API_KEY'].strip()
    bd='----ilal'+uuid.uuid4().hex; parts=[]
    def fld(n,v): parts.append(('--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n%s\r\n'%(bd,n,v)).encode())
    fld('model',J.get('model','gpt-image-2')); fld('prompt',J['prompt']); fld('size',J.get('size','1536x1024'))
    fld('quality',J.get('quality','high')); fld('n','1')
    for k,v in J.get('extra',{}).items(): fld(k,v)
    for p in J['images']:
        mt=mimetypes.guess_type(p)[0] or 'image/jpeg'
        parts.append(('--%s\r\nContent-Disposition: form-data; name="image[]"; filename="%s"\r\nContent-Type: %s\r\n\r\n'%(bd,os.path.basename(p),mt)).encode()+open(R+'/'+p,'rb').read()+b'\r\n')
    body=b''.join(parts)+('--%s--\r\n'%bd).encode()
    try:
        q=urllib.request.Request("https://api.openai.com/v1/images/edits",data=body,headers={"Authorization":"Bearer "+K,"Content-Type":"multipart/form-data; boundary="+bd})
        r=json.load(urllib.request.urlopen(q,timeout=600)); open(O+'/'+J.get('name','image.png'),'wb').write(base64.b64decode(r['data'][0]['b64_json']))
    except urllib.error.HTTPError as e: errs.append('ERR '+e.read().decode()[:300].replace(K,'[key]'))
    except Exception as e: errs.append('ERR '+str(e).replace(K,'[key]'))
else: errs.append('unknown job type')
open(O+'/done.txt','w').write('\n'.join(errs))
