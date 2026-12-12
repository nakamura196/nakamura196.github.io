---
title: "AI・デジタルアーカイブ・デジタル人文学"
lang: ja
order: 7
permalink: /ja/topics/ai-da-dh/
alt_url: /topics/ai-da-dh/
summary: "AI による史料の読み取りを手元の端末で行い、その結果を公開する。KotenOCR、Local OCR、ArchiveBase。"
projects: [ArchiveBase, KotenOCR, Local OCR, Digital Literary Map]
---

AI は、史料の文字の読み取り（手書き・版本の OCR）、録音の書き起こし、人名・地名・日付の抽出ができるようになりました。デジタルアーカイブと人文学にとっての課題は、その結果を、確かめ、引用し、再利用できる形で公開することと、小さなプロジェクトでも費用を抑えて続けられるようにすることです。近年は、IIIF・TEI・デジタル保存で得た知見を、1 つの基盤にまとめる取り組みを進めています。

## ArchiveBase

[ArchiveBase](https://ab.ldas.jp/) は、デジタルアーカイブ・デジタルライブラリを公開・運用するためのホスティング基盤です。1 つの環境で多くのプロジェクトを受け入れ、それぞれが IIIF の画像、TEI/XML の翻刻テキスト、全文検索、DTS API を備えます。すべての登録を API キーで認証する REST API から行えるので、管理画面を使わずに、コマンドラインや AI エージェントからライブラリを作ることができます。例として、国立国会図書館の「れきおん」の録音を Whisper の書き起こしと IIIF で検索できるようにした[歴史的音源の検索](https://ab.ldas.jp/na-kamura-1263/rekion)があります。

<figure>
  <img src="/images/topics/ai-archivebase-ja.jpg" alt="ArchiveBase で公開中のサイトの一覧から、画像・説明・点数の付いた 3 件を並べた画面" loading="lazy">
  <figcaption markdown="span">ArchiveBase で公開中のサイトの一覧（一部。いずれも試作）。オランダ東インド会社の日本関係文書、国立国会図書館の資料の表情・感情表現の検索、MEI で符号化した楽譜が並ぶ。（[一覧を開く](https://ab.ldas.jp/)）</figcaption>
</figure>

## KotenOCR

[KotenOCR](https://kotenocr.ldas.jp/) は、古典籍のくずし字や、明治以降の活字を撮影するだけで文字にするアプリです。国立国会図書館の OCR モデル（NDL古典籍OCR-Lite・NDLOCR-Lite）を使い、読み取りは端末の中だけで行うので、画像が外に出ることはありません。iPhone・iPad 版を公開しており、Android 版は試験中です。

<figure>
  <img src="/images/topics/ai-kotenocr-ja.jpg" alt="KotenOCR の iPhone の画面 3 点。くずし字の行に枠を付けた画像、番号付きの読み取り結果、最初の画面" loading="lazy">
  <figcaption markdown="span">iPhone 版の KotenOCR。『源氏物語』（東京大学総合図書館所蔵、画像を改変）の各行に枠と番号を付け、読み取った文字を下に並べる。（[アプリの紹介](https://kotenocr.ldas.jp/)）</figcaption>
</figure>

## Local OCR

[Local OCR](https://lo.ldas.jp/) は、手元のコンピュータ（macOS・Windows）や iPhone で画像から文字を読み取るアプリです。くずし字・現代の日本語・多言語の活字のための複数の OCR エンジンを、モデルをダウンロードして使えます。IIIF の画像を読み込み、結果を TEI/XML で書き出すので、そのまま TEI の道具に渡せます（[GitHub](https://github.com/nakamura196/local-ocr)）。

<figure>
  <img src="/images/topics/ai-local-ocr-ja.jpg" alt="左に行ごとの枠を付けた写本の画像、右に各行の読み取り結果を並べた Local OCR の画面" loading="lazy">
  <figcaption markdown="span">Mac 版の Local OCR で『竹取物語』（[国立国会図書館所蔵](https://dl.ndl.go.jp/pid/1287221)）を NDL古典籍OCR-Lite で読み取ったところ。左が画像から見つけた行、右が各行の読み取り結果（修正前）。（[アプリの紹介](https://lo.ldas.jp/)）</figcaption>
</figure>

## 日本のデジタル文学地図（実験版）

[デジタル文学地図 Experimental](https://dlm.ldas.jp/ja) は、「日本のデジタル文学地図」のための実験的な道具の集まりです。文学作品・資料を地図の上に置くことと、AI による RAG 検索（プロジェクトの資料から答えを探し、出典とともに示す検索）を試しています。
