---
title: "TEI"
lang: ja
order: 4
permalink: /ja/topics/tei/
alt_url: /topics/tei/
summary: "TEI ガイドラインで古典や史料のテキストを構造化する。Awase、デジタル源氏物語、デジタル延喜式、デジタル水滸伝、渋沢栄一ダイアリー、DTS の API、CETEIcean。"
projects: [Awase, Utsushi, TEI Genetic Editions Viewer, デジタル源氏物語, デジタル延喜式, デジタル水滸伝, 渋沢栄一ダイアリー]
---

TEI（Text Encoding Initiative）ガイドラインは、研究のためのテキストを XML で記述する共通の方法です。本文の文字だけでなく、写本どうしの異同、人物や場所、話し手、頁の画像との対応も記述できます。TEI で記述したテキストは、最初のウェブサイトが無くなった後も、検索や表示、別の用途に使い続けられます。日本と中国の古典を TEI で記述し、それを読むための道具を作っています。

## Awase

[Awase](https://awase.ldas.jp/)（合せ）は、TEI 文書の要素を 1 つの画面にまとめて表示するビューアです。縦書き・横書きの本文、IIIF の頁の画像、対訳、異文、固有表現、話し手、地図、年表を並べて見ることができます。XSLT で書いた表示様式、2 つの IIIF マニフェストの画像と翻刻の比較、DTS（Distributed Text Services）のコレクションの閲覧も備えています。静的なウェブアプリケーションとして動きます（[GitHub](https://github.com/nakamura196/awase)）。

<figure>
  <img src="/images/topics/tei-awase.jpg" alt="Awase で源氏物語の桐壺巻を縦書きで表示し、右に異文の一覧を出した画面" loading="lazy">
  <figcaption markdown="span">Awase で『校異源氏物語』の桐壺巻を縦書きで表示したところ。本文の点線は諸本で読みが分かれる箇所で、右の欄にそれぞれの異文が並ぶ。（[この画面を開く](https://awase.ldas.jp/ja/viewer/?u=https%3A%2F%2Ftei-eaj.github.io%2Fkoui%2Fdata%2F01_with_wit_images.xml&dir=v)）</figcaption>
</figure>

## Utsushi

[Utsushi](https://tei-editor.ldas.jp/)（写し。旧称 TEI/OCR Editor）は、デジタル化した資料を TEI/XML で翻刻するためのウェブの編集画面です。IIIF の頁の画像を本文の隣に表示し、ブラウザの中で OCR を行い、翻刻の各部分を頁の上の位置と結び付ける領域（zone）と行を、描いたり直したりできます。

<figure>
  <img src="/images/topics/tei-utsushi.jpg" alt="左に翻刻した行、右に行ごとの領域に番号を付けたページ画像を並べた Utsushi" loading="lazy">
  <figcaption markdown="span">Utsushi の英語のサンプル。左の翻刻の各行が、右のページ画像の番号付きの領域と結び付いている。（[サンプルを開く](https://tei-editor.ldas.jp/en/editor?sample=english)）</figcaption>
</figure>

## TEI Genetic Editions Viewer

[TEI Genetic Editions Viewer](https://ge-viewer.ldas.jp/) は、ジャン＝ジャック・ルソーの『ジュネーヴ草稿』のデジタル校訂版の試作です。生成論的校訂版（genetic edition）は、本文がどのように書かれたか、つまり紙面上の削除・加筆・書き換えを記録します。TEI で記述したこれらの推敲の層を、草稿の画像とともに表示します。

<figure>
  <img src="/images/topics/tei-genetic-viewer.jpg" alt="翻刻、書き換えのタイムライン、写本の画像の 3 つの欄" loading="lazy">
  <figcaption markdown="span">TEI Genetic Editions Viewer。ルソーのジュネーヴ草稿の 1 ページを、翻刻・書き換えのタイムライン・写本の画像の 3 つで見せる。（[サンプルを開く](https://ge-viewer.ldas.jp/ja/main)）</figcaption>
</figure>

## デジタル源氏物語

[デジタル源氏物語](https://genji.dl.itc.u-tokyo.ac.jp/)は、『校異源氏物語』の本文を TEI で記述し、写本・版本の IIIF の画像と結び付けた、『源氏物語』の研究のためのプラットフォームです。[校異源氏物語テキストDB](https://kouigenjimonogatari.github.io/) では、全 54 帖の TEI を、LOD・DTS API とともに公開しています。役割は[プロジェクト](/ja/projects/#digital-genji)の頁を参照してください。

<figure>
  <img src="/images/topics/tei-genji.jpg" alt="デジタル源氏物語のトップページ" loading="lazy">
  <figcaption markdown="span">[デジタル源氏物語](https://genji.dl.itc.u-tokyo.ac.jp/)のトップページ。メニューから、画像とテキストを並べた閲覧、異文の比較、テキスト DB などに進める。</figcaption>
</figure>

## デジタル延喜式

[デジタル延喜式](https://khirin-t.rekihaku.ac.jp/engishiki/)は、国立歴史民俗博物館との共同研究で、『延喜式』（10 世紀の法典の施行細則）を TEI で記述し、原本の IIIF の画像とともに表示するものです。本文の構造化とビューアの構築を担当しました。

<figure>
  <img src="/images/topics/tei-engishiki.jpg" alt="左に写本の画像、右に構造化した本文を並べた延喜式のビューワ" loading="lazy">
  <figcaption markdown="span">デジタル延喜式。左に写本、右に TEI の本文を並べる。条文に番号が付き、語句が注記されている。（[この巻を開く](https://khirin-t.rekihaku.ac.jp/engishiki/viewer/5)）</figcaption>
</figure>

## デジタル水滸伝

[デジタル水滸伝](https://suikoden.ldas.jp/)は、明代刊本『水滸伝』諸本の翻刻を TEI で公開するものです。本文と画像を並べて比べ、注記した人名・地名を物語の中でたどることができます。

<figure>
  <img src="/images/topics/tei-suikoden.jpg" alt="左に縦書きの本文、右に刊本の画像を並べた水滸伝のビューワ" loading="lazy">
  <figcaption markdown="span">デジタル水滸伝。劉興我本の巻一の冒頭を、刊本の画像と並べて表示している。青い字は人名。（[この巻を開く](https://suikoden.ldas.jp/data/%E5%8A%89%E8%88%88%E6%88%91%E6%9C%AC%E5%B7%BB%E4%B8%80.html)）</figcaption>
</figure>

## 渋沢栄一ダイアリー

[渋沢栄一ダイアリー](https://shibusawa-dlab.github.io/app1/)は、『渋沢栄一伝記資料』別巻第 1・第 2 に収められた渋沢栄一の日記（1868〜1930 年）と集会日時通知表を、TEI で公開するものです。国立歴史民俗博物館の総合資料学奨励研究（2020 年度）として、渋沢栄一記念財団とともに行いました。本文からの日付の抽出と、サイトの構築を担当しました。本文を TEI・HTML・PDF・EPUB で提供し、記述した情報からカレンダー・地図・人物のネットワーク・Ngram Viewer を作っています。

<figure>
  <img src="/images/topics/tei-shibusawa-calendar.jpg" alt="日記の年ごとの件数の棒グラフと、年と月の表が並ぶカレンダー" loading="lazy">
  <figcaption markdown="span">渋沢栄一ダイアリーのカレンダー。TEI に記述した日付から、年ごとの件数（上）と月ごとの件数（表）を出している。（[カレンダーを開く](https://shibusawa-dlab.github.io/app1/calendar)）</figcaption>
</figure>

## Distributed Text Services（DTS）

[DTS](https://dtsapi.org/) は、テキストの一覧と、その一部（巻・歌・行など）を共通の方法で取り出すための API です。DTS に対応したビューワが 1 つあれば、多くのプロジェクトのテキストを読めます。上のプロジェクトのほか、次のサイトで DTS を公開しています。

- 校異源氏物語テキストDB: オープンソースの TypeScript のサーバによる [DTS 1.0 の API](https://genji.ldas.jp/api/dts)（[GitHub](https://github.com/nakamura196/dts-typescript)）
- デジタル延喜式・デジタル水滸伝: DTS の応答を静的な JSON ファイルとしてサイトに置き、サーバを使わない（[延喜式](https://khirin-t.rekihaku.ac.jp/engishiki/api/dts/index.json)、[水滸伝](https://suikoden.ldas.jp/api/dts/collections.json)）
- [U-Renja](https://u-renja.toyobunko-lab.jp/)（東洋文庫）: 嘉興版大蔵経の OCR テキストを TEI で 1 冊ずつ公開し、IIIF マニフェストと結び付けている（[DTS](https://u-renja.toyobunko-lab.jp/api/dts)）。サイトの翻刻ビューワ自体も、この API から 1 ページずつ本文を取って表示している
- [東京大学附属図書館 狩野文庫](https://kanokp.lib.u-tokyo.ac.jp/)（[DTS](https://kanokp.lib.u-tokyo.ac.jp/api/dts)）
- [dip-s](https://dip-s.lab.hi.u-tokyo.ac.jp/): 東京大学史料編纂所の史料集の OCR テキスト（[DTS](https://dip-s.lab.hi.u-tokyo.ac.jp/api/dts)）
- [MEI viewer](https://github.com/nakamura196/mei-viewer): 楽譜の構造化データ（MEI）を、GitHub Pages 上の静的な DTS の API で公開（[DTS](https://nakamura196.github.io/mei-viewer/dts/index.json)）

<figure>
  <img src="/images/topics/tei-urenja-viewer.jpg" alt="左に縦書きの本文、右にページの画像を並べた U-Renja のビューワ" loading="lazy">
  <figcaption markdown="span">U-Renja の翻刻ビューワ。左の本文は、サイトの DTS の API から 1 ページずつ取り、右の IIIF の画像と並べて表示している。（[このページを開く](https://u-renja.toyobunko-lab.jp/api/tei-viewer/001-01?canvas=https%3A%2F%2Fu-renja.toyobunko-lab.jp%2Fapi%2Fiiif%2F2%2F001-01%2Fcanvas%2Fp6)）</figcaption>
</figure>

読む側では、[Awase](https://awase.ldas.jp/) がどの DTS の入口でも開けます。

<figure>
  <img src="/images/topics/tei-dts-catalog.jpg" alt="入口の URL を入れる欄と、例の一覧が並ぶ Awase の DTS カタログ" loading="lazy">
  <figcaption markdown="span">Awase の DTS カタログ。DTS の入口の URL を入れるか、例から選ぶ。例には上の校異源氏物語のほか、DraCor・Alpheios・Perseus など海外のプロジェクトも並ぶ。（[カタログを開く](https://awase.ldas.jp/ja/dts/)）</figcaption>
</figure>

## CETEIcean

[CETEIcean](https://github.com/TEIC/CETEIcean) は、TEI の各要素を同じ名前の HTML のカスタム要素に置き換えて、ブラウザで表示するライブラリです。TEI の記述が CSS やスクリプトからそのまま使えます。[ゲーテ自署付書簡](https://utda.github.io/goethe/)と森鷗外『[Von West nach Ost](https://utda.github.io/ogai/)』（東京大学デジタルアーカイブ）、[Domesday Book のテキストビューワ](https://gdb.ldas.jp/)といった小規模なエディションで使っています。東洋文庫の講習会で使う [DOCX → TEI の変換ツール](https://toyo-bunko.github.io/tei-tools/)でも、変換結果の表示に使っています。Awase の表示部も同じ考え方に従っていますが、`innerHTML` を使わずに要素を 1 つずつ作ります。外から読み込んだ TEI にスクリプトが紛れていても動きません。


<figure>
  <img src="/images/topics/tei-ceteicean-goethe.jpg" alt="書誌、翻刻した書簡、画像を並べたゲーテ書簡のエディション" loading="lazy">
  <figcaption markdown="span">CETEIcean で表示したゲーテの書簡。左が TEI のヘッダ、中央が本文（注記した語に色が付く）、右が IIIF の画像。（[エディションを開く](https://utda.github.io/goethe/)）</figcaption>
</figure>

## 関連する論文

[デジタル人文学](/ja/topics/digital-humanities/#tei)の頁にまとめています。
