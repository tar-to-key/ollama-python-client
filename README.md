# Ollama Python Client

公式Ollama Pythonライブラリを使用したシンプルなクライアント実装。Docker Composeを使用してOllamaとOpen WebUIを簡単にセットアップできます。

## 機能

- **Ollama API連携**: ローカルで実行されるOllamaサーバーとのチャット機能
- **モデル管理**: インストール済みモデルの一覧取得
- **画像解析**: LLaVAモデルを使用した画像認識・説明生成
- **Docker統合**: Ollama + Open WebUIの簡単なセットアップ
- **Web UI**: ブラウザベースのチャットインターフェース（Open WebUI）

## 必要要件

- Python 3.12以上
- Docker & Docker Compose
- uv（Pythonパッケージマネージャー）

## セットアップ

### 1. Ollamaサーバーの起動

```bash
docker compose up -d
```

これにより以下のサービスが起動します：
- **Ollama**: ポート11434でAPIサーバーが起動
- **Open WebUI**: ポート8080でWebインターフェースが起動

### 2. Pythonパッケージのインストール

```bash
uv sync
```

### 3. モデルのダウンロード（初回のみ）

#### テキストチャット用モデル

```bash
docker exec -it ollama ollama pull llama3.2
```

または、Open WebUI（http://localhost:8080）にアクセスして、Webインターフェースからモデルをダウンロードすることもできます。

#### 画像解析用モデル（LLaVA）

画像解析機能を使用するには、LLaVAモデルをセットアップする必要があります：

1. **モデルファイルのダウンロード** (ホスト側で実行)

```bash
# モデルファイルをダウンロード (約5GB)
wget https://huggingface.co/xtuner/llava-llama-3-8b-v1_1-gguf/resolve/main/llava-llama-3-8b-v1_1-mmproj-f16.gguf
wget https://huggingface.co/xtuner/llava-llama-3-8b-v1_1-gguf/resolve/main/llava-llama-3-8b-v1_1-int4.gguf
wget -O OLLAMA_MODELFILE_INT4 https://huggingface.co/xtuner/llava-llama-3-8b-v1_1-gguf/resolve/main/OLLAMA_MODELFILE_INT4
```

2. **Dockerコンテナにコピー**

```bash
docker cp llava-llama-3-8b-v1_1-mmproj-f16.gguf ollama:/root/.ollama/
docker cp llava-llama-3-8b-v1_1-int4.gguf ollama:/root/.ollama/
docker cp OLLAMA_MODELFILE_INT4 ollama:/root/.ollama/
```

3. **Ollamaモデルの作成**

```bash
docker exec ollama ollama create llava-llama3 -f /root/.ollama/OLLAMA_MODELFILE_INT4
```

4. **動作確認**

```bash
docker exec ollama ollama list
# llava-llama3 が表示されればOK
```

## 使い方

### テキストチャット (main.py)

```bash
uv run python main.py
```

スクリプトは以下の処理を実行します：
1. 利用可能なモデルの一覧を表示
2. 最初のモデルでチャットを実行
3. AIからの応答を表示

### 画像解析 (image_ana.py)

```bash
# 基本的な使い方
uv run python image_ana.py <画像ファイルパス>

# 質問を指定して解析
uv run python image_ana.py image.jpg "この画像には何が写っていますか?"

# 英語で質問
uv run python image_ana.py photo.png "What objects can you see in this image?"
```

**使用例:**

```bash
# 画像の内容を詳しく説明
uv run python image_ana.py sample.jpg

# 特定の質問をする
uv run python image_ana.py diagram.png "この図の構造を説明してください"
uv run python image_ana.py screenshot.png "このUIの問題点を指摘してください"
```

**機能:**

- 自動でLLaVAモデルを検出して使用
- ストリーミング形式でリアルタイム応答表示
- 日本語・英語の質問対応
- バイト列形式による効率的な画像送信

**注意:**

- LLaVAモデルは英語で応答することが多いです
- より日本語に近い応答を得るには、プロンプトを工夫してください
- 結果をファイルに保存する場合: `uv run python image_ana.py image.jpg > output.txt`

### Open WebUI

ブラウザで http://localhost:8080 にアクセスすると、チャットインターフェースが利用できます。

**注意**: デフォルト設定では認証が無効化されています（ローカル開発用）。

## プロジェクト構造

```
.
├── main.py              # テキストチャット用スクリプト
├── image_ana.py         # 画像解析用スクリプト
├── docker-compose.yml   # Docker Compose設定
├── pyproject.toml       # Pythonプロジェクト設定
├── uv.lock              # 依存関係ロックファイル
├── .gitignore           # Git除外設定
├── .python-version      # Python バージョン指定
├── docs/                # 詳細ドキュメント
│   ├── README.md        # ドキュメント目次
│   ├── setup.md         # セットアップガイド
│   ├── llava-setup.md   # LLaVAモデルセットアップ
│   ├── troubleshooting.md  # トラブルシューティング
│   └── api-reference.md # API リファレンス
└── ollama/              # Ollamaデータ永続化ディレクトリ
    └── models/          # ダウンロードされたモデル
```

## 📚 詳細ドキュメント

より詳細な情報は [docs/](docs/) ディレクトリを参照してください：

- **[セットアップガイド](docs/setup.md)** - インストールと初期設定
- **[LLaVAセットアップ](docs/llava-setup.md)** - 画像解析モデルの設定
- **[トラブルシューティング](docs/troubleshooting.md)** - 問題解決ガイド
- **[API リファレンス](docs/api-reference.md)** - 関数仕様とコード例

## よくある質問

### 接続エラーが発生する

→ `docker compose up -d` でOllamaサーバーを起動してください。

### モデルが見つからない

→ [セットアップガイド](docs/setup.md)を参照してモデルをダウンロードしてください。

### 画像解析が英語で返ってくる

→ LLaVAモデルは英語で応答することが多いです。詳細は[トラブルシューティング](docs/troubleshooting.md)を参照してください。

## 参考リンク

- [Ollama公式サイト](https://ollama.com/)
- [Ollama Python ライブラリ](https://github.com/ollama/ollama-python)
- [Ollama API ドキュメント](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [Open WebUI](https://github.com/open-webui/open-webui)
