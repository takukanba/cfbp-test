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
