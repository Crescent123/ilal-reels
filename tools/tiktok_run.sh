#!/bin/bash
# usage: bash tools/tiktok_run.sh [count=2]
# Picks the next TikTok clips by fixed rules and pushes Upload-Post jobs; the workflow logs each post itself.
# Order: archived IG-proven clips (tools/ig_plays.json, most plays first) -> queue s8 -> queue s7. Story clips only.
# Skips: tools/social_skip.json, anything already on TikTok (post_log or post/jobs). Never trend/drive files.
N=${1:-2}; MODE=${2:-proven}; cd "$(dirname "$0")/.." || exit 1; git pull -q
git fetch -q origin trial-posted 2>/dev/null; ARCH=$(git ls-tree --name-only FETCH_HEAD 2>/dev/null)
Q=$(bash tools/queue_list.sh 2>/dev/null | awk '{print $1}')
PICKS=$(ARCH="$ARCH" Q="$Q" N="$N" MODE="$MODE" python3 - <<'PY'
import json,glob,os,re
log=[json.loads(l) for l in open('tools/post_log.jsonl') if l.strip()]
done={d.get('file') for d in log if d.get('platform')=='tiktok'}
for f in glob.glob('post/jobs/*.json'):
    try: d=json.load(open(f))
    except Exception: continue
    if d.get('platforms')==['tiktok']: done.add(d['video'].split('/')[-1])
skip=set(json.load(open('tools/social_skip.json')))
plays=json.load(open('tools/ig_plays.json')).get('plays',{})
# 28 Nov: ig_plays.json went stale -> use the latest fixed-age snapshot plays of every IG post (both accounts)
for l in open('tools/snapshots.jsonl'):
    try: s=json.loads(l)
    except Exception: continue
    f=s.get('file')
    if f: plays[f]=max(plays.get(f,0),s.get('plays') or 0)
arch=os.environ['ARCH'].split(); q=os.environ['Q'].split()
ok=lambda f:('_story_' in f or '_explainer_' in f) and f not in done and f not in skip
st=[('trial-posted',f) for f in sorted([f for f in arch if ok(f) and '_story_' in f and plays.get(f,0)>=10000],key=lambda f:-plays[f])]
# 29 Nov (Hilal OK'd "do u"): TikTok = only IG-proven clips (>=10K plays as an IG trial, either account), most plays first,
# 3 a day. Week of 16-22 Nov (12/day of leftovers) fell to a 324-view median. Pass MODE=all to use the old leftover order.
if os.environ.get('MODE')=='proven':
    import datetime
    day=(datetime.datetime.utcnow()-datetime.timedelta(hours=5)).strftime('%Y-%m-%d')   # Toronto day (approx.)
    today=sum(1 for d in log if d.get('platform')=='tiktok' and d.get('event')=='posted' and
              (datetime.datetime.fromisoformat(d['t'].replace('Z',''))-datetime.timedelta(hours=5)).strftime('%Y-%m-%d')==day)
    # 30 Nov: also count TikTok jobs already PUSHED today (the log line only lands when the workflow finishes, so a re-run
    # inside the same task posted a 2nd clip 5 min later). post/jobs/<unix>_<rand>.json
    import time
    for f in glob.glob('post/jobs/*.json'):
        try:
            d=json.load(open(f)); ts=int(os.path.basename(f).split('_')[0])
        except Exception: continue
        if d.get('platforms')==['tiktok'] and time.strftime('%Y-%m-%d',time.gmtime(ts-5*3600))==day and \
           d['video'].split('/')[-1] not in {x.get('file') for x in log if x.get('platform')=='tiktok'}: today+=1
    room=max(0,min(1,3-today))   # hard cap: 1 per run, 3 per Toronto day, whatever N the task passes
    if not st:   # 1 Dec: nothing proven left -> @_ilal_'s recent clips, most plays first (Hilal: post the same stuff as ilal)
        import datetime as _d
        cut=(_d.datetime.utcnow()-_d.timedelta(days=3)).strftime('%Y-%m-%d')
        rec=[d['file'] for d in log if d.get('event')=='posted' and not d.get('account') and d.get('platform') in (None,'instagram')
             and d.get('t','')>=cut and '_story_' in (d.get('file') or '')]
        st=[('trial-posted',f) for f in sorted(set(rec),key=lambda f:-plays.get(f,0)) if f in arch and ok(f)]
    for b,f in st[:room]: print(b,f)
    raise SystemExit
# then every story clip already posted as an IG trial (either account), newest first (Hilal 28 Nov: "9 for IG and the same or old 9 for TikTok")
igf=[d.get('file') for d in log if d.get('event')=='posted' and d.get('platform') in (None,'instagram') and '_story_' in (d.get('file') or '')]
st+=[('trial-posted',f) for f in reversed(igf) if f in arch and ok(f) and ('trial-posted',f) not in st]
st+=[('trial-queue',f) for f in q if ok(f) and '_story_' in f and '_s8_' in f]
st+=[('trial-queue',f) for f in q if ok(f) and '_story_' in f and '_s7_' in f]
try: pool=json.load(open('tools/tiktok_pool.json')).get('files',[])
except Exception: pool=[]
st+=[('trial-queue',f) for f in pool if f in q and ok(f) and ('trial-queue',f) not in st]  # salvage drops (28 Nov)
st+=[('trial-posted',f) for f in arch if ok(f) and '_story_' in f and re.search(r'_s[78]_',f) and ('trial-posted',f) not in st]
# explainers (Hilal, 8 Nov: "post the explainers on tiktok too"): already-on-Instagram ones first, then queued
ex=[('trial-posted',f) for f in sorted(arch) if ok(f) and '_explainer_' in f]+[('trial-queue',f) for f in q if ok(f) and '_explainer_' in f]
c=[]
while (st or ex) and len(c)<int(os.environ['N']):   # 28 Nov: stories first; an explainer only every 3rd pick
    if st: c.append(st.pop(0))
    if ex and len(c)<int(os.environ['N']) and (len(c)%3==2 or not st): c.append(ex.pop(0))
for b,f in c: print(b,f)
PY
)
[ -n "$PICKS" ] || { echo "nothing eligible for TikTok"; exit 0; }
echo "$PICKS" | while read B F; do
  J=$(mktemp); python3 -c "
import json,sys;b,f=sys.argv[1],sys.argv[2]
json.dump({'user':'default','platforms':['tiktok'],'video':f'https://raw.githubusercontent.com/Crescent123/ilal-reels/{b}/{f}',
 'title':'القصة كاملة فيوتيوب: ilal Stories 🎧','fields':{'privacy_level':'PUBLIC_TO_EVERYONE'},
 'log':{'src':'explainer' if '_explainer_' in f else 'story','file':f,'platform':'tiktok','note':'tiktok_run.sh'}},open(sys.argv[3],'w'),ensure_ascii=False)" "$B" "$F" "$J"
  timeout 90 bash tools/post.sh "$J" | head -1; rm -f "$J"
  echo "pushed $F"; sleep $((120 + RANDOM % 120))
done
