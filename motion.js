/* 動き（スクロールで現れる表示）。全ページ共通。2026-12-27
   トップ：.hero と .sec の中身を順に出す。
   ほかのページ：最初の見出しまわりと、図・表・カードなどのまとまりだけ出す。本文の段落は動かさない。
   地域ページの区ごとのカード（section.card）は、選ぶと表示が切り替わるので動かさない。
   相談フォームと送信後のページには入れない。「動きを減らす」設定の端末では何もしない。 */
(function(){var d=document,h=d.documentElement;
if(!('IntersectionObserver' in window)||(window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches))return;
var G='.cards,.topics,.timeline,.chips,.btns,.stages,.nextsteps',els=[],seen=[];
function push(e){if(seen.indexOf(e)<0){seen.push(e);els.push(e);}}
function add(e){if(e.classList.contains('blob')||e.tagName==='SCRIPT'||e.tagName==='STYLE')return;
 if(e.matches(G)&&e.children.length){for(var i=0;i<e.children.length;i++)push(e.children[i]);}else push(e);}
d.querySelectorAll('.hero .wrap > *, .sec .wrap > *').forEach(add);
var m=d.querySelector('main');
if(m){var n=0;m.querySelectorAll('p.eyebrow,h1,p.lead,p.meta').forEach(function(e){if(n<4&&!e.closest('.hero,.sec')){n++;push(e);}});
 var B='.fig,.tc,.hb,.mine,.box,.facts,.cite,.endmail,.card,.cards>*,section.grp,table,figure,ol.flow,ul.key,img.photo';
 var bl=[];m.querySelectorAll(B).forEach(function(e){if(e.closest('details,form,.hero,.sec')||e.matches('section.card'))return;bl.push(e);});
 bl.forEach(function(e){for(var p=e.parentElement;p&&p!==m;p=p.parentElement){if(bl.indexOf(p)>=0)return;}push(e);});}
if(!els.length)return;
els.forEach(function(e){if(e.getBoundingClientRect().bottom<0)return;e.classList.add('rv-i');});h.classList.add('rv');
var io=new IntersectionObserver(function(es){var k=0;es.forEach(function(x){if(!x.isIntersecting)return;var e=x.target;e.style.setProperty('--rv-d',Math.min(k++,6)*70+'ms');e.classList.add('rv-on');io.unobserve(e);});},{rootMargin:'0px 0px -8% 0px',threshold:.05});
els.forEach(function(e){if(e.classList.contains('rv-i'))io.observe(e);});
function sweep(){els.forEach(function(e){var r=e.getBoundingClientRect();if(r.top<innerHeight&&r.bottom>0)e.classList.add('rv-on');});}
setTimeout(sweep,1500);window.addEventListener('pageshow',sweep);window.addEventListener('hashchange',function(){setTimeout(sweep,300);});
})();
