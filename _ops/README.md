# 研究ノート・Instagram 自動公開の仕組み（Claude用）
- このフォルダはJekyllによりWebサイトには公開されない（先頭が _ のため）。ただしGitHubのリポジトリでは見える。
- 作業場所が消えたら: git clone 後に `bash _ops/restore.sh`
- 作業したら: `bash _ops/sync.sh`
- 毎日21時: publish.py N → stage.sh N → Windsor.ai create_carousel_post（instagram, takukanba）
- 決定事項の正本: Google Docs「研究ノート｜候補リストと下書き…」17.、AI作業ログ
- 2026-12-19追加（集客改善）: 研究ノートを新しく公開するときは、①記事の<head>に og:* と Article の構造化データを入れる（no6.html を手本に）②前の号に「次のノート」リンクを足す ③sitemap.xml に <url> を1行足す（publish.py は sitemap を更新しない）。困りごと別ページは /soudan/ に置く。
- 2026-12-19追加（計測）: 全ページの</head>直前にGoogleアナリティクス（G-QZ8GDL5XGT）のタグ、フッターに利用の一文を入れている。新しいページ・研究ノートの新号にも同じ2つを入れる（no6.html を手本に）。index.html の google-site-verification のmetaタグは消さない。


## 2026-12-19 追記（Claude・集客まわり）
- 下層ページのフッターは共通の9リンク（トップ／かんしゃく・切り替え／ことばの相談／基礎レッスン／教材／自閉スペクトラム症とABA／研究ノート／横浜市のエリア／無料相談）。新しい研究ノートも同じフッターにする。
- 研究ノートの本文の最後（.back の前）に「あわせて読む：/autism-aba.html」の1行を入れる。
- 困りごとページは /soudan/ に置く（kirikae-kanshaku.html、kotoba.html）。新しいページを足したら sitemap.xml とフッターにも足す。
- autism-aba.html は出典つきの解説ページ。数字や出典を足すときは、書誌を確認してから。

## 2026-12-19 追記（Claude・Instagram連携）
- Instagramプロフィールに貼るURL: https://takukanba.com/links.html?utm_source=instagram&utm_medium=social&utm_campaign=bio （links.html は /research/ の一番上のノートを自動で「最新」に表示する）
- 新しい研究ノートには、.back の直前に `<p class="note igline">このノートは、Instagram（@takukanba）でも…</p>` を入れる（no6.html を手本に）。フッター末尾にも Instagram（@takukanba）リンクを入れる。
- DMでの個別相談は受けない（ページにも明記）。

## 2026-12-27 追記（区ページのまとめ）
- 横浜市18区のページは area/yokohama.html の1枚にまとめた。area/ の18区のファイルは転送用なので、2027年12月までは消さない。gen_area.py は動かさない（18区の古いページが作り直されるため）。
- 県内32市町村の相談先は area/kanagawa-ken.html、公的データは area/kanagawa-data.html。

## 2026-12-27 追記（読みものの分け方）
- 読みものは3つ：場面別ガイド（/guide/、困りごとの場面から探す）、支援の考え方（/kangaekata/、場面が変わっても使える土台）、研究ノート（/research/、論文の紹介）。
- 新しい記事のアドレスは今までどおり直下（例 /douga-sumaho.html）。足すのは、①一覧ページの当てはまる見出しの下（本文と構造化データ）②全ページのフッターの同じ分類 ③links.html の同じ分類 ④sitemap.xml。
- 記事の上の小さな見出しは「分類 ｜ 題材」、いちばん下に「分類の一覧」のボタン、パンくずは3段。トップには1本ずつ足さない。

## 2026-12-27 追記（無料相談のフォーム）
- 相談のボタン（無料で15〜20分、相談する）の行き先は /soudan/form.html。選ぶと相談のメールの文ができ、送る人が自分のメールから送る。中身はどこにも保存しない。
- 新しい記事でも、ボタンは /soudan/form.html、その下に「ふつうのメールで書く」のリンクを置く（soudan/kotoba.html を手本に）。
- フォームの質問の直しは、form.html の中の Q だけ。選んだ内容を計測タグに送らない。

## 2026-12-27 追記（Claude・動き）
- 全ページ共通の「スクロールで現れる動き」を入れた。部品は /motion.css と /motion.js の2つ。強さ・速さを変えるときは motion.css だけ直す。
- 各ページは </head> の直前に `<link rel="stylesheet" href="/motion.css">`、</body> の直前に `<script src="/motion.js"></script>` を入れている。新しいページ・研究ノートの新号にも同じ2行を入れる（入れなくても表示は崩れない。動きが出ないだけ）。
- 入れていないページ：soudan/form.html（相談フォーム）、thanks.html、404.html、area/ の転送用ページ。入力の途中で画面が動かないようにするため。
- 動かすもの：トップは .hero と .sec の中身。ほかのページは最初の見出しまわりと、図・表・カードなどのまとまりだけ。本文の段落と、地域ページの区ごとのカードは動かさない。
- 元に戻すとき：コミット eb54e45 と 7338558 を取り消す。

## 2026-12-31 追記（無料相談の入口とフォーム）
- トップと3か月プログラムの申込ボタンは「無料相談を申し込む 15〜20分・0円」。行き先は /soudan/form.html。
- フォームの必須は、年齢・困っていること・けがや安全の心配・神庭の勤務先の利用の4つ。頻度、時期、通っている所は「もう少しくわしく」の中（任意、Q の more:1）。
- 計測の contact_form_send は「メール画面を開いた数」。申込の完了数として数えない。完了は届いたメールで数える。
- 終了後の確認（1か月後・3か月後）は、メール・無料。index.html と program.html の両方に書いてある。
