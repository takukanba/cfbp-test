# 区ごとの相談ページを作る（area/<slug>.html）。実行: python3 _ops/gen_area.py
import re, json
B='https://takukanba.com'
SRC='https://www.city.yokohama.lg.jp/kenko-iryo-fukushi/fukushi-kaigo/fukushi/kankobutsu/pdf/annai10.files/0360_20260529.pdf'
CENTERS=[('横浜市東部地域療育センター',['鶴見区','神奈川区']),('横浜市中部地域療育センター',['西区','中区','南区']),('よこはま港南地域療育センター',['港南区','栄区']),('横浜市西部地域療育センター',['保土ケ谷区','旭区','瀬谷区']),('横浜市南部地域療育センター',['磯子区','金沢区']),('地域療育センターあおば',['青葉区']),('横浜市北部地域療育センター',['緑区','都筑区']),('横浜市戸塚地域療育センター',['戸塚区','泉区']),('横浜市総合リハビリテーションセンター',['港北区'])]
SLUG={'鶴見区':'tsurumi','神奈川区':'kanagawa','西区':'nishi','中区':'naka','南区':'minami','保土ケ谷区':'hodogaya','磯子区':'isogo','金沢区':'kanazawa','港北区':'kohoku','戸塚区':'totsuka','港南区':'konan','旭区':'asahi','緑区':'midori','瀬谷区':'seya','栄区':'sakae','泉区':'izumi','青葉区':'aoba','都筑区':'tsuzuki'}
ORDER=list(SLUG)
tpl=open('area/yokohama.html').read()
def make(w):
    c,ws=[x for x in CENTERS if w in x[1]][0]
    others=[x for x in ws if x!=w]
    slug=SLUG[w]; url=f'{B}/area/{slug}.html'
    title=f'横浜市{w}の子どもの行動相談（かんしゃく・切り替え・ことば）｜こどもと家族の行動相談室'
    desc=f'横浜市{w}にお住まいの、1歳〜小学校低学年のお子さんの保護者のための行動相談です。{w}の公的な相談先（区役所のこども家庭支援課、{c}）とあわせてご案内します。診断不問・オンライン対応・無料相談15〜20分。'
    ld=[{"@context":"https://schema.org","@type":"ProfessionalService","name":"こどもと家族の行動相談室（Child & Family Behavior Practice）","url":B+"/","image":B+"/images/og.jpg","description":desc,"areaServed":{"@type":"AdministrativeArea","name":"横浜市"+w},"address":{"@type":"PostalAddress","addressLocality":"横浜市","addressRegion":"神奈川県","addressCountry":"JP"}},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"トップ","item":B+"/"},{"@type":"ListItem","position":2,"name":"横浜市の訪問エリア","item":B+"/area/yokohama.html"},{"@type":"ListItem","position":3,"name":"横浜市"+w,"item":url}]}]
    s=tpl
    s=re.sub(r'<title>.*?</title>',lambda m:f'<title>{title}</title>',s,count=1)
    s=re.sub(r'<meta name="description" content=".*?">',lambda m:f'<meta name="description" content="{desc}">',s,count=1)
    s=s.replace(B+'/area/yokohama.html"',url+'"')
    s=re.sub(r'<meta property="og:title" content=".*?">',lambda m:f'<meta property="og:title" content="横浜市{w}の子どもの行動相談">',s,count=1)
    s=re.sub(r'<meta property="og:description" content=".*?">',lambda m:f'<meta property="og:description" content="{desc}">',s,count=1)
    s=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>',s,count=1,flags=re.S)
    same=('同じセンターの担当区域には、'+'・'.join(f'<a href="/area/{SLUG[o]}.html">{o}</a>' for o in others)+'もあります。') if others else ''
    body=f'''<p class="eyebrow">横浜市{w}</p>
<h1>横浜市{w}で、<br>子どもの行動を相談したい方へ</h1>
<p class="lead">かんしゃく、切り替え、ことば。{w}にお住まいで、お子さんの行動について「どこに相談すればいいのか」と迷っている保護者の方へ、{w}の公的な相談先と、当相談室でできることをまとめました。</p>
<h2>{w}の公的な相談先</h2>
<p>まず知っておきたい、横浜市の公的な窓口です。費用や利用方法は、それぞれの窓口にご確認ください。</p>
<ul>
<li><b>{w}役所（福祉保健センター）のこども家庭支援課</b>：お子さんの発達や子育ての相談ができる、区の窓口です。</li>
<li><b>{c}</b>：発達に心配のあるお子さんの相談や療育を行う機関です。横浜市の資料では、{w}が担当区域になっています。{same}</li>
</ul>
<p class="note">地域療育センターの担当区域は、横浜市の資料「<a href="{SRC}" rel="noopener">福祉のあんない（療育・教育）</a>」で確認しました。最新の情報は横浜市の公式サイトでご確認ください。</p>
<h2>当相談室でできること</h2>
<p>こどもと家族の行動相談室は、医療機関や福祉サービスではなく、保護者と一緒に、家庭での関わり方を組み立てる相談サービスです。通っている事業所や病院と併用いただけます。診断名がなくても相談できます。</p>
<ul>
<li><a href="/soudan/kirikae-kanshaku.html">かんしゃく・切り替え</a>：遊びの終わり、外出前、お風呂など、次の行動に移る場面</li>
<li><a href="/soudan/kotoba.html">ことば・コミュニケーション</a>：要求の伝え方、やりとり、気持ちや困りごとの伝え方</li>
<li>食事・トイレ・身支度：毎日の生活習慣を、小さなステップに分けて練習する</li>
<li><a href="/lesson.html">ことばと学びの基礎レッスン</a>：ABLLS-RやVB-MAPPで今できていることを確かめ、お子さんに合う目標を一緒に決めます</li>
</ul>
<p class="note">対象はおおむね1歳〜小学校低学年です。医療機関ではないため、診断・投薬・治療は行いません。結果をお約束することはできません。</p>
<h2>{w}での受け方</h2>
<p>オンラインでの面談は、{w}のどこにお住まいでもご利用いただけます。拠点は横浜です。横浜市内では、オンラインの面談と家庭訪問のどちらもご利用いただけます。訪問の日程と交通費は、最初の無料相談でご相談します。</p>
<p>すぐに危険があるときや、夜間の急な体調の変化、保護者の方がつらいときは、<a href="/#urgent">急ぎのときの連絡先</a>をご覧ください。</p>
<h2>相談の始め方</h2>
<ol>
<li>困っている場面を、短くメールで送る</li>
<li>無料相談の日時を、メールで相談して決める</li>
<li>15〜20分の無料相談で、お力になれるかをお伝えする</li>
</ol>
<div class="back"><a class="btn p" href="/#contact">無料で相談する（15〜20分）</a><a class="btn s" href="/#fee">料金を見る</a><a class="btn s" href="/area/yokohama.html">横浜市のほかの区を見る</a></div>'''
    i=s.index('<main><div class="wrap">')+len('<main><div class="wrap">'); j=s.index('</div></main>')
    s=s[:i]+'\n'+body+'\n'+s[j:]
    for x in re.findall(r'ld\+json">(.*?)</script>',s,re.S): json.loads(x)
    open(f'area/{slug}.html','w').write(s)
for w in ORDER: make(w)
# 一覧ページの区名をリンクに
s=open('area/yokohama.html').read()
for w in ORDER:
    s=s.replace(f'<li>横浜市{w}</li>',f'<li><a href="/area/{SLUG[w]}.html">横浜市{w}</a></li>')
open('area/yokohama.html','w').write(s)
# sitemap
sm=open('sitemap.xml').read()
add=''.join(f'  <url><loc>{B}/area/{SLUG[w]}.html</loc><lastmod>2026-12-19</lastmod></url>\n' for w in ORDER if f'/area/{SLUG[w]}.html' not in sm)
sm=sm.replace('</urlset>',add+'</urlset>')
open('sitemap.xml','w').write(sm)
print('ok',len(ORDER))
