---
title: "ミニマルコンピューティング"
lang: ja
order: 2
permalink: /ja/topics/minimal-computing/
alt_url: /topics/minimal-computing/
summary: "サーバが要らず、何年も動き続ける静的なサイト。CollectionBuilder と Endings の原則。"
projects: [CollectionBuilder, archives-lite, Endings Project]
---

ミニマルコンピューティングは、できるだけ少ない仕組みでデジタルの成果を作る考え方です。データベースとサーバの代わりに素の HTML ファイルを使い、外部のライブラリへの依存を減らし、データは開かれた形式でサイトと一緒に置きます。こうしたサイトは配信の費用がほとんどかからず、どこへでも複製でき、プロジェクトの予算が尽きた後も動き続けます。日本のデジタルアーカイブの多くは、保守を続けないと動かないサーバの上にあり、保守が止まると閉じてしまいます。可能なところから、この形にサイトを移しています。

## CollectionBuilder

[CollectionBuilder](https://collectionbuilder.github.io/)（アイダホ大学図書館）は、メタデータの表とファイルのフォルダから、Jekyll でデジタルコレクションのサイトを作る道具です。英語の資料ではよく動きますが、標準の検索は、単語の間に空白を置かない中国語・日本語・韓国語にうまく対応していません。これを補うアドオンを作りました。

- [cjk_index](https://rubygems.org/gems/cjk_index): 辞書を使わない中国語・日本語・韓国語の全文検索（Ruby とブラウザだけで動く）と、その [CollectionBuilder 用アドオン](https://github.com/nakamura196/cjk-search_cb-add-on)
- [static_iiif](https://github.com/nakamura196/static_iiif): サイトを組み立てるときに、IIIF のレベル 0 の画像ファイル（大きな画像だけタイルにする）と Presentation 3 のマニフェストを作る。その [CollectionBuilder 用アドオン](https://github.com/nakamura196/static-iiif_cb-add-on)は、Universal Viewer で表示する
- [博物館風テーマ](https://github.com/nakamura196/cb-museum-theme): モダンと博物館風の見た目、ライト・ダークの切り替え
- [CB-multilingual](https://nakamura196.github.io/cb-multilingual/): 複数の言語で公開するコレクションのためのテンプレート。画面の文言はすべて、言語ごとに 1 つのファイルから取る
- [CollectionBuilder ドキュメント 日本語版](https://cb.ldas.jp/ja/): 公式ドキュメントを日本語に訳したもの。日本語のコレクションを作る手順（CJK 検索のアドオンを使う例）も加えている

<figure>
  <img src="/images/topics/mc-cjk-search.jpg" alt="元の CollectionBuilder の検索と、CJK 検索の件数を並べた表" loading="lazy">
  <figcaption markdown="span">同じ 58 点の目録を 2 つの方法で検索した結果。元の CollectionBuilder の検索は前処理で漢字を消してしまうため「鳥瞰図」で 0 件、cjk_index の検索では 2 件見つかる。旧字と新字（圖と図）も同じものとして扱う。（[試す](https://nakamura196.github.io/cb-ja-demo/compare.html)）</figcaption>
</figure>

## archives-lite

[archives-lite](https://github.com/nakamura196/archives-lite) は、アーカイブズの目録（階層記述）を公開するための軽い仕組みです。ArchivesSpace の中心の機能を、1 つの CSV ファイルから作る静的なサイトで置き換えます。ISAD(G) の項目による階層の記述、日本語の全文検索（ブラウザの中で動く）、IIIF の画像の表示、EAD3 の書き出しを備えています。目録を入力する管理画面も用意していますが、公開するサイトにはサーバが要りません。

- [ドキュメント](https://nakamura196.github.io/archives-lite/)
- [デモ](https://nakamura196.github.io/archives-lite-demo/): 国立公文書館デジタルアーカイブの目録データ（CC0）から、太政官・内閣関係の 4 つの資料群、28,074 件を 1 つの CSV ファイルにまとめて作った目録のサイト

## Endings Project

[Endings Project](https://endings.uvic.ca/)（ヴィクトリア大学）は、予算が尽きた後も残るデジタル・エディションのための[原則](https://endings.uvic.ca/principles.html)をまとめています。サーバ側の処理を使わない、外部に依存しない、各ページが単独で、JavaScript が無くても使える、URL を変えない、各ページに版と日付を示す、などです。サイトを作るときや作り直すときの点検表として使っています。[校異源氏物語テキストDB](https://kouigenjimonogatari.github.io/) はこの原則に沿って作り直しました。CDN から読み込んでいたライブラリを同梱し、巻の一覧と和歌 795 首を静的な HTML に書き出し、変更のたびに HTML の検証とリンクの検査を行っています。

<figure>
  <img src="/images/topics/mc-koui.jpg" alt="巻ごとに HTML・TEI/XML・LOD・DTS・PDF・EPUB のボタンが並ぶ一覧" loading="lazy">
  <figcaption markdown="span">校異源氏物語テキストDB の巻の一覧。巻ごとに HTML・TEI/XML・LOD・DTS・PDF・EPUB を用意している。すべて前もって書き出した静的なファイル。（[サイトを開く](https://kouigenjimonogatari.github.io/)）</figcaption>
</figure>

テキストの API も、サーバ無しで提供できます。デジタル延喜式とデジタル水滸伝は、[DTS](/ja/topics/tei/#distributed-text-servicesdts) の応答を静的な JSON ファイルとして書き出しています。あわせて、公開されている Omeka S のコレクションが実際にどのくらいの頻度で変わるかを計測し、静的なサイトで足りる範囲を確かめています（論文を準備中）。

## この形で作ったサイト

- [校異源氏物語テキストDB](https://kouigenjimonogatari.github.io/): 『源氏物語』全 54 帖の TEI を、Endings の原則に沿った静的なページで公開（上の節を参照）
- [このウェブサイト](https://nakamura196.github.io/ja/): GitHub Pages 上の Jekyll による静的なサイト。業績・講演・作品等の一覧は [リポジトリ](https://github.com/nakamura196/nakamura196.github.io) の中に JSON ファイルとして持ち、毎日 researchmap と照合している
- [東洋文庫 紙質分析データベース](https://toyobunko-lab.jp/paper/): Omeka S から CollectionBuilder の静的なサイトに作り替えた（URL は同じ）
- 地域文化資源デジタルアーカイブ（谷根千）: 地域雑誌『谷中・根津・千駄木』1〜10 号（1984〜）を IIIF の画像で公開。メニューや翻刻は JavaScript なしで動き、更新は ResourceSync で知らせる
- [CB デモ：東京大学の東アジア資料](https://nakamura196.github.io/cb-ja-demo/): 東京大学デジタルアーカイブの 58 点（農学生命科学図書館の植物図譜など、漢文の『朝鮮王朝実録』、小倉文庫の朝鮮語資料）。CB-multilingual のテンプレートから作り、CJK 検索・静的 IIIF・博物館風テーマを使っている。日本語版と英語版がある
- [古典籍諸本 714 冊の非本文コマ](https://nakamura196.github.io/shohon-nontext-cb/): 76,381 コマに付けた「字の有無」「定規・カラーチャート・挿絵の有無」のデータセットを確かめるための CollectionBuilder のサイト（IIIF と cjk_index を使用）

<figure>
  <img src="/images/topics/mc-shohon-nontext.jpg" alt="字の有無、ページの種別、撮影用具で絞り込める一覧画面" loading="lazy">
  <figcaption markdown="span">古典籍諸本の非本文コマの一覧。字の有無、ページの種別（表紙・見返し・白紙・挿絵など）、定規やカラーチャートの有無、判定の確かめ方で絞り込める。（[一覧を開く](https://nakamura196.github.io/shohon-nontext-cb/browse.html)）</figcaption>
</figure>


<figure>
  <img src="/images/topics/mc-toyo-paper.jpg" alt="検索欄のある東洋文庫 紙質分析データベースのトップページ" loading="lazy">
  <figcaption markdown="span">Omeka S から CollectionBuilder に移した東洋文庫 紙質分析データベース。検索はブラウザの中で動く。（[サイトを開く](https://toyobunko-lab.jp/paper/)）</figcaption>
</figure>