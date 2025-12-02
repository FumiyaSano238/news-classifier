# news-classifier
AI-powered news classification app using Gemini API
# AIニュース分類アプリ

Gemini APIを使用してニュース記事に自動でタグ付けを行うアプリケーションです。

## 📌 機能

- **3つのカテゴリ**：ビジネス・経済、スポーツ、エンターテイメント
- **リアルタイムニュース取得**：RSSフィードから最新ニュースを取得
- **AI自動タグ生成**：Gemini APIによる記事のタグ付け
- **各カテゴリ10件以上**のニュース表示

## 🎬 デモ

### カテゴリ変更から表示までのフロー

1. ユーザーがカテゴリボタンをクリック
2. バックエンドが対応するRSSフィードを取得（Yahoo!ニュース）
3. 各ニュース記事のタイトルをGemini APIに送信
4. AIが適切な3つのタグを生成
5. タグ付きニュース一覧を画面に表示

## 🏗️ システム構成図
┌─────────────┐ ┌──────────────┐ ┌─────────┐
│ │カテゴリ │ │タグ生成 │ │
│ フロント │────────→│ バックエンド │────────→│ Gemini │
│ エンド │←────────│ (Python) │←────────│ API │
│ (HTML/CSS/JS)│ニュース│ │ タグ │ │
└─────────────┘ └──────────────┘ └─────────┘
↓ ↑
RSS取得
↓ ↑
┌──────────────┐
│ Yahoo! │
│ ニュースRSS │
└──────────────┘

## 🛠️ 使用技術

- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Backend**: Python 3.8+, Flask
- **API**: Google Gemini API
- **RSS Parser**: feedparser
- **その他**: python-dotenv, flask-cors

## 📋 必要環境

- Python 3.8以上
- Gemini APIキー（[Google AI Studio](https://aistudio.google.com/)で取得）
- インターネット接続（RSS取得のため）

## 🚀 セットアップ手順

### 1. リポジトリのクローン

```bash
git clone https://github.com/FumiyaSano238/news-classifier.git
cd news-classifier
