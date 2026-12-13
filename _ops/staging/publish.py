import re, shutil, sys
REPO = '/home/claude/cfbp-test'
ITEMS = {
    2: ('「先生に話しにくい」と感じたら　専門家と保護者の関係を考えた論文', '2026年12月14日', '専門家と保護者の関係についての論文（2019年）'),
    3: ('一人で遊ぶのが好きな子　8分の観察で見えたこと', '2026年12月15日', '大人と遊ぶことが楽しいかを8分で確かめた研究（2026年）'),
}
n = int(sys.argv[1])
title, date, sub = ITEMS[n]
shutil.copy(f'/home/claude/staging/no{n}.html', f'{REPO}/research/no{n}.html')

# research index: lead sentence (once) + newest item first
p = f'{REPO}/research/index.html'
s = open(p).read()
lead_old = '<p class="lead">海外の行動分析学の論文を読み、'
lead_new = '<p class="lead">研究ノートは、私が海外の論文を読んで学んだことの記録です。行動分析学の論文を読み、'
if lead_new not in s:
    s = s.replace(lead_old, lead_new, 1)
item = f'<li><a href="/research/no{n}.html">No.{n}　{title}</a><span>{date} ・ {sub}</span></li>'
if f'no{n}.html' not in s:
    s = s.replace('<ul class="list">\n', '<ul class="list">\n' + item + '\n', 1)
open(p, 'w').write(s)

# top page: newest first, keep latest 3
p = f'{REPO}/index.html'
s = open(p).read()
m = re.search(r'(<section class="sec" id="learning">.*?<ul class="topics">)(.*?)(</ul>)', s, re.S)
items = re.findall(r'<li>.*?</li>', m.group(2), re.S)
new = f'<li><b><a href="research/no{n}.html">研究ノート No.{n}　{title}</a></b><span>{date}</span></li>'
if f'no{n}.html' not in m.group(2):
    items = [new] + items
items = items[:3]
s = s[:m.start(2)] + ''.join(items) + s[m.end(2):]
open(p, 'w').write(s)
print('ok', n)
