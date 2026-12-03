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

## KotenOCR

[KotenOCR](https://kotenocr.ldas.jp/) は、古典籍のくずし字や、明治以降の活字を撮影するだけで文字にするアプリです。国立国会図書館の OCR モデル（NDL古典籍OCR-Lite・NDLOCR-Lite）を使い、読み取りは端末の中だけで行うので、画像が外に出ることはありません。iPhone・iPad 版を公開しており、Android 版は試験中です。

## Local OCR

[Local OCR](https://lo.ldas.jp/) は、手元のコンピュータ（macOS・Windows）や iPhone で画像から文字を読み取るアプリです。くずし字・現代の日本語・多言語の活字のための複数の OCR エンジンを、モデルをダウンロードして使えます。IIIF の画像を読み込み、結果を TEI/XML で書き出すので、そのまま TEI の道具に渡せます（[GitHub](https://github.com/nakamura196/local-ocr)）。

## 日本のデジタル文学地図（実験版）

[デジタル文学地図 Experimental](https://dlm.ldas.jp/ja) は、「日本のデジタル文学地図」のための実験的な道具の集まりです。文学作品・資料を地図の上に置くことと、AI による RAG 検索（プロジェクトの資料から答えを探し、出典とともに示す検索）を試しています。
