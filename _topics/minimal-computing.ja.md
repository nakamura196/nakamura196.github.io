---
title: "ミニマルコンピューティング"
lang: ja
order: 2
permalink: /ja/topics/minimal-computing/
alt_url: /topics/minimal-computing/
summary: "サーバが要らず、何年も動き続ける静的なサイト。CollectionBuilder と Endings の原則。"
projects: [CollectionBuilder, Endings Project]
---

ミニマルコンピューティングは、できるだけ少ない仕組みでデジタルの成果を作る考え方です。データベースとサーバの代わりに素の HTML ファイルを使い、外部のライブラリへの依存を減らし、データは開かれた形式でサイトと一緒に置きます。こうしたサイトは配信の費用がほとんどかからず、どこへでも複製でき、プロジェクトの予算が尽きた後も動き続けます。日本のデジタルアーカイブの多くは、保守を続けないと動かないサーバの上にあり、保守が止まると閉じてしまいます。可能なところから、この形にサイトを移しています。

## CollectionBuilder

[CollectionBuilder](https://collectionbuilder.github.io/)（アイダホ大学図書館）は、メタデータの表とファイルのフォルダから、Jekyll でデジタルコレクションのサイトを作る道具です。英語の資料ではよく動きますが、標準の検索は、単語の間に空白を置かない中国語・日本語・韓国語にうまく対応していません。これを補うアドオンを作りました。

- [cjk_index](https://rubygems.org/gems/cjk_index): 辞書を使わない中国語・日本語・韓国語の全文検索（Ruby とブラウザだけで動く）と、その [CollectionBuilder 用アドオン](https://github.com/nakamura196/cjk-search_cb-add-on)
- [静的 IIIF アドオン](https://github.com/nakamura196/static-iiif_cb-add-on): サイトを組み立てるときに IIIF マニフェストを作り、Universal Viewer で表示する
- [博物館風テーマ](https://github.com/nakamura196/cb-museum-theme): モダンと博物館風の見た目、ライト・ダークの切り替え

## Endings Project

[Endings Project](https://endings.uvic.ca/)（ヴィクトリア大学）は、予算が尽きた後も残るデジタル・エディションのための[原則](https://endings.uvic.ca/principles.html)をまとめています。サーバ側の処理を使わない、外部に依存しない、各ページが単独で、JavaScript が無くても使える、URL を変えない、各ページに版と日付を示す、などです。サイトを作るときや作り直すときの点検表として使っています。[校異源氏物語テキストDB](https://kouigenjimonogatari.github.io/) はこの原則に沿って作り直しました。CDN から読み込んでいたライブラリを同梱し、巻の一覧と和歌 795 首を静的な HTML に書き出し、変更のたびに HTML の検証とリンクの検査を行っています。

## この形で作ったサイト

- [校異源氏物語テキストDB](https://kouigenjimonogatari.github.io/): 『源氏物語』全 54 帖の TEI を、Endings の原則に沿った静的なページで公開（上の節を参照）
- [このウェブサイト](https://nakamura196.github.io/ja/): GitHub Pages 上の Jekyll による静的なサイト。業績・講演・作品等の一覧は [リポジトリ](https://github.com/nakamura196/nakamura196.github.io) の中に JSON ファイルとして持ち、毎日 researchmap と照合している
- [東洋文庫 紙質分析データベース](https://toyobunko-lab.jp/paper/): Omeka S から CollectionBuilder の静的なサイトに作り替えた（URL は同じ）
- 地域文化資源デジタルアーカイブ（谷根千）: 地域雑誌『谷中・根津・千駄木』1〜10 号（1984〜）を IIIF の画像で公開。メニューや翻刻は JavaScript なしで動き、更新は ResourceSync で知らせる
- [CollectionBuilder CJK テンプレート](https://nakamura196.github.io/cb-cjk-template/): CJK 検索・静的 IIIF・博物館風テーマを組み込んだ、すぐに使えるテンプレート（東京大学農学生命科学図書館の 34 点を使った[日本語のデモ](https://nakamura196.github.io/cb-ja-demo/)もある）
