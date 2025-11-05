# セットアップガイド

## 必要要件

- Python 3.12以上
- Docker & Docker Compose
- uv（Pythonパッケージマネージャー）

## インストール手順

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

### 3. モデルのダウンロード

#### テキストチャット用モデル

```bash
docker exec -it ollama ollama pull llama3.2
```

または、Open WebUI（http://localhost:8080）にアクセスして、Webインターフェースからモデルをダウンロードすることもできます。

#### 画像解析用モデル（LLaVA）

画像解析機能を使用するには、LLaVAモデルをセットアップする必要があります。詳細は [llava-setup.md](llava-setup.md) を参照してください。

## 動作確認

### テキストチャット

```bash
uv run python main.py
```

### 画像解析

```bash
uv run python image_ana.py <画像ファイルパス>
```

## トラブルシューティング

問題が発生した場合は、[troubleshooting.md](troubleshooting.md) を参照してください。
