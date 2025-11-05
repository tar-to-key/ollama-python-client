# Ollama Python Client - ドキュメント

このディレクトリには、Ollama Python Clientの詳細なドキュメントが含まれています。

## 📚 ドキュメント一覧

### 🚀 はじめに

- **[setup.md](setup.md)** - セットアップガイド
  - 必要要件、インストール手順、動作確認

### 🖼️ 画像解析

- **[llava-setup.md](llava-setup.md)** - LLaVA画像解析モデルのセットアップ
  - モデルの概要、詳細なセットアップ手順、使用例、トラブルシューティング

### 🔧 トラブルシューティング

- **[troubleshooting.md](troubleshooting.md)** - トラブルシューティングガイド
  - 一般的な問題、画像解析関連、Docker関連、Python関連、パフォーマンス

### 📖 API リファレンス

- **[api-reference.md](api-reference.md)** - API リファレンス
  - テキストチャット関数、画像解析関数、エラーハンドリング、CLI仕様

## 📂 クイックリンク

### 初めての方へ

1. [必要要件の確認](setup.md#必要要件)
2. [セットアップ手順](setup.md#インストール手順)
3. [動作確認](setup.md#動作確認)

### 画像解析を使いたい方へ

1. [LLaVAモデルのダウンロード](llava-setup.md#1-モデルファイルのダウンロード)
2. [モデルのセットアップ](llava-setup.md#2-dockerコンテナへのコピー)
3. [使用例](llava-setup.md#使用例)

### 問題が発生した方へ

1. [接続エラー](troubleshooting.md#ollamaサーバーに接続できない)
2. [モデルが見つからない](troubleshooting.md#モデルが見つからない)
3. [画像解析のエラー](troubleshooting.md#画像解析関連)

### 開発者向け

1. [API仕様](api-reference.md)
2. [エラーハンドリング](api-reference.md#エラーハンドリング)
3. [パフォーマンスに関する注意事項](api-reference.md#パフォーマンスに関する注意事項)

## 🎯 よくある質問

### Q: LLaVAモデルが英語で応答します

A: [画像解析が英語で返ってくる](troubleshooting.md#画像解析が英語で返ってくる) を参照してください。プロンプトを工夫することで改善できます。

### Q: Dockerが起動しません

A: [Docker Composeが起動しない](troubleshooting.md#docker-composeが起動しない) を参照してください。

### Q: メモリ不足エラーが発生します

A: [メモリ不足](troubleshooting.md#メモリ不足) を参照してください。Docker Desktopのメモリ割り当てを8GB以上に増やしてください。

### Q: モデルの読み込みが遅いです

A: [モデルの読み込みが遅い](troubleshooting.md#モデルの読み込みが遅い) を参照してください。初回実行時は正常な動作です。

## 🔗 外部リソース

- [Ollama公式サイト](https://ollama.com/)
- [Ollama Python ライブラリ](https://github.com/ollama/ollama-python)
- [Ollama API ドキュメント](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [Open WebUI](https://github.com/open-webui/open-webui)
- [LLaVA公式サイト](https://llava-vl.github.io/)

## 📝 フィードバック

ドキュメントに関するフィードバックや改善提案は、プロジェクトのIssueで受け付けています。

---

最終更新: 2025年11月
