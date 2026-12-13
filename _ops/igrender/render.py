import re,sys,pathlib
from playwright.sync_api import sync_playwright
src=pathlib.Path('/home/claude/canvas3/project')
out=pathlib.Path('/home/claude/igrender/out')
blob={'/_blob/ed530e3838c78c4ede4634eb0d3f3e1f':'file:///home/claude/icon_book_tight.jpg'}
names=['N1-1','N1-2','N1-3','N1-4','N1-5','N1-6','Main','S2','S3','S4','S5','S6','N3-1','N3-2','N3-3','N3-4','N3-5','N3-6']
css="body{margin:0}"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for n in names:
        h=(src/f'{n}.dc.html').read_text()
        body=h.split('</helmet>',1)[1].split('</x-dc>',1)[0]
        for k,v in blob.items(): body=body.replace(k,v)
        body=body.replace("'Shippori Mincho', serif","'Noto Serif CJK JP', serif").replace("'Zen Maru Gothic', sans-serif","'Noto Sans CJK JP', sans-serif")
        html=f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'
        f=out/f'{n}.html'; f.write_text(html)
        pg.goto(f.as_uri()); pg.wait_for_timeout(200)
        # overflow check
        ov=pg.evaluate("()=>{const r=document.body.firstElementChild;return [r.scrollHeight,r.clientHeight,r.scrollWidth,r.clientWidth]}")
        pg.screenshot(path=str(out/f'{n}.jpg'),type='jpeg',quality=92,clip={'x':0,'y':0,'width':1080,'height':1350})
        print(n,ov)
    b.close()
