#!/usr/bin/env python3
"""Re-edit an existing rendered story clip WITHOUT new images (salvage, Hilal 28 Nov: "don't waste the images").

usage: python3 tools/reedit.py IN.mp4 OUT.mp4 [--start S] [--end E] [--title "سؤال جديد؟"]

- --start/--end: seconds INSIDE the clip body (before the 3.8 s end slide). Cut on word boundaries (use a transcript).
  The original end slide (last 3.8 s) is always kept and appended. Audio joins with a 60 ms crossfade.
- --title: covers the old burned title (top band, y 200–380) with a dark band and draws the new title in the
  same Cairo 900 yellow style as storyreel/build.py.
The voice is only cut, never processed (Hilal's rule).
"""
import argparse, json, os, subprocess, sys, tempfile
END = 3.8
ap = argparse.ArgumentParser(); ap.add_argument('inp'); ap.add_argument('out')
ap.add_argument('--start', type=float, default=0.0); ap.add_argument('--end', type=float); ap.add_argument('--title')
a = ap.parse_args()
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'storyreel', 'assets') + '/'
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', a.inp],
                           capture_output=True, text=True).stdout)
body = dur - END
e = min(a.end if a.end else body, body); s = max(0.0, a.start)
if e - s < 5: sys.exit('segment too short')
wd = tempfile.mkdtemp()
ov = None
if a.title:
    from playwright.sync_api import sync_playwright
    html = f"""<html><head><meta charset=utf-8><style>@font-face{{font-family:Cairo;src:url('file://{A}Cairo.ttf');font-weight:200 1000}}
*{{margin:0;padding:0}}html,body{{width:1080px;height:1920px;background:transparent;overflow:hidden;position:relative}}
.band{{position:absolute;top:200px;left:0;right:0;height:190px;background:linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,.97) 15%,rgba(0,0,0,.97) 85%,rgba(0,0,0,0) 100%)}}
.t{{position:absolute;top:255px;left:120px;right:150px;text-align:center;direction:rtl;font-family:Cairo;font-weight:900;font-size:58px;color:#FFC426;text-shadow:0 3px 12px rgba(0,0,0,.95)}}
</style></head><body><div class=band></div><div class=t>{a.title}</div></body></html>"""
    open(wd + '/t.html', 'w').write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto('file://' + wd + '/t.html'); pg.wait_for_timeout(400)
        pg.evaluate("""document.fonts.ready.then(()=>{const e=document.querySelector('.t');let f=58;e.style.whiteSpace='nowrap';
          while(e.scrollWidth>810&&f>34){f-=2;e.style.fontSize=f+'px'}})"""); pg.wait_for_timeout(200)
        pg.screenshot(path=wd + '/ov.png', omit_background=True); b.close()
    ov = wd + '/ov.png'
run = lambda c: subprocess.run(c, check=True)
# body segment (+ optional title overlay)
seg = ['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{s:.3f}', '-t', f'{e - s:.3f}', '-i', a.inp]
if ov:
    seg += ['-i', ov, '-filter_complex', '[0:v][1:v]overlay=0:0[v]', '-map', '[v]', '-map', '0:a']
seg += ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-r', '30', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', wd + '/b.mp4']
run(seg)
run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{body:.3f}', '-i', a.inp, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
     '-r', '30', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', wd + '/e.mp4'])
bd = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wd + '/b.mp4'],
                          capture_output=True, text=True).stdout)
run(['ffmpeg', '-loglevel', 'error', '-y', '-i', wd + '/b.mp4', '-i', wd + '/e.mp4', '-filter_complex',
     f'[0:v][1:v]concat=n=2:v=1:a=0[v];[0:a][1:a]acrossfade=d=0.06[a]', '-map', '[v]', '-map', '[a]',
     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', a.out])
print(json.dumps({'out': a.out, 'body': round(e - s, 2), 'total': round(e - s + END, 2), 'title': a.title}))
