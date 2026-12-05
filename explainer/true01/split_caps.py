import json
d=json.load(open('data.json')); out=[]
for a,b,txt in d['cap']:
    w=txt.split()
    if len(txt)<=24: out.append([a,b,txt]); continue
    chunks=[];cur=''
    for x in w:
        if cur and len(cur)+1+len(x)>22: chunks.append(cur);cur=x
        else: cur=(cur+' '+x).strip()
    chunks.append(cur); tot=sum(len(c) for c in chunks); t=a
    for c in chunks: e=t+(b-a)*len(c)/tot; out.append([t,e,c]); t=e
d['cap']=out; json.dump(d,open('data.json','w'),ensure_ascii=False); print(len(out),'caption lines, max',max(len(c[2]) for c in out))
