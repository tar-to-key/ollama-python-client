# トラブルシューティング

Ollama Python Clientの使用中に発生する可能性のある問題と解決方法をまとめています。

## 一般的な問題

### Ollamaサーバーに接続できない

**症状**:
```text
エラー: Ollamaが起動していないようです。
```

**解決方法**:

1. Ollamaコンテナが起動しているか確認：
   ```bash
   docker ps | grep ollama
   ```

2. 起動していない場合はサーバーを起動：
   ```bash
   docker compose up -d
   ```

3. ポート11434が使用可能か確認：
   ```bash
   netstat -an | grep 11434
   # または
   lsof -i :11434
   ```

### モデルが見つからない

**症状**:
```text
利用可能なモデルがありません。
```

**解決方法**:

1. インストール済みモデルを確認：
   ```bash
   docker exec ollama ollama list
   ```

2. モデルをダウンロード：
   ```bash
   # テキストモデル
   docker exec -it ollama ollama pull llama3.2

   # その他の推奨モデル
   docker exec -it ollama ollama pull mistral
   docker exec -it ollama ollama pull phi3
   ```

3. 利用可能なモデル一覧: https://ollama.com/library

## 画像解析関連

### ビジョンモデルが見つからない

**症状**:
```text
エラー: ビジョンモデルが見つかりません。
```

**解決方法**:

LLaVAモデルをセットアップしてください。詳細は [llava-setup.md](llava-setup.md) を参照。

### 画像ファイルが見つからない

**症状**:
```text
エラー: 画像ファイルが見つかりません: /path/to/image.jpg
```

**解決方法**:

1. ファイルパスが正しいか確認：
   ```bash
   ls -l /path/to/image.jpg
   ```

2. 絶対パスまたは相対パスで指定：
   ```bash
   # 絶対パス
   uv run python image_ana.py /home/user/images/photo.jpg

   # 相対パス
   uv run python image_ana.py ./images/photo.jpg
   ```

3. ファイルの読み取り権限を確認：
   ```bash
   chmod 644 image.jpg
   ```

### 画像解析が英語で返ってくる

**症状**:
日本語で質問しても英語で応答が返される。

**原因**:
LLaVAモデルは英語のデータセットで学習されているため、英語での応答が多い。

**解決方法**:

1. **プロンプトを明示的に指定**:
   ```bash
   uv run python image_ana.py image.jpg "日本語で答えてください。この画像には何が写っていますか？"
   ```

2. **質問を具体的に**:
   ```bash
   uv run python image_ana.py diagram.png "この図の主要な要素を日本語で3つ挙げてください。"
   ```

3. **英語結果を翻訳**:
   ```bash
   # 結果をファイルに保存
   uv run python image_ana.py image.jpg > /tmp/result.txt

   # 翻訳ツールや他のLLMで日本語化
   ```

### モデルの読み込みが遅い

**症状**:
初回実行時に時間がかかる。

**原因**:
モデルがメモリに読み込まれるまでに時間がかかります（約5-10秒）。

**解決方法**:
- 正常な動作です。2回目以降は高速化されます。
- より高速なレスポンスが必要な場合は、軽量モデル（phi3など）を検討してください。

## Docker関連

### Docker Composeが起動しない

**症状**:
```text
Error: Cannot connect to the Docker daemon
```

**解決方法**:

1. Dockerが起動しているか確認：
   ```bash
   docker info
   ```

2. Dockerサービスを起動：
   ```bash
   # Linux
   sudo systemctl start docker

   # macOS/Windows
   Docker Desktopを起動
   ```

### ポートが既に使用されている

**症状**:
```text
Error: port is already allocated
```

**解決方法**:

1. ポート使用状況を確認：
   ```bash
   # ポート11434を確認
   lsof -i :11434

   # ポート8080を確認
   lsof -i :8080
   ```

2. docker-compose.ymlでポートを変更：
   ```yaml
   services:
     ollama:
       ports:
         - "11435:11434"  # 別のポートに変更
   ```

### メモリ不足

**症状**:
```text
OOMKilled (Out of Memory)
```

**解決方法**:

1. Docker Desktopのメモリ割り当てを増やす（推奨: 8GB以上）

2. 軽量モデルを使用：
   ```bash
   docker exec -it ollama ollama pull phi3:mini
   ```

3. 不要なコンテナを停止：
   ```bash
   docker ps -a
   docker stop <container_id>
   ```

## Python関連

### uvコマンドが見つからない

**症状**:
```text
command not found: uv
```

**解決方法**:

uvをインストール：
```bash
# Linux/macOS
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### パッケージのインストールエラー

**症状**:
```text
error: Failed to install package
```

**解決方法**:

1. キャッシュをクリア：
   ```bash
   uv cache clean
   ```

2. 再インストール：
   ```bash
   uv sync --reinstall
   ```

3. Python バージョンを確認：
   ```bash
   python --version
   # Python 3.12以上が必要
   ```

## パフォーマンス

### 応答速度が遅い

**原因と解決方法**:

1. **モデルサイズ**:
   - 大きいモデル（70B）は遅い
   - 小さいモデル（7B, 3B）を検討

2. **ハードウェア**:
   - GPU利用を検討（NVIDIAのみ）
   - メモリ不足の場合は増設

3. **ネットワーク**:
   - ローカル実行なので基本的に影響なし
   - Dockerのネットワーク設定を確認

### メモリ使用量が多い

**解決方法**:

1. 量子化モデルを使用：
   ```bash
   # int4量子化モデル（メモリ効率的）
   docker exec -it ollama ollama pull llama3.2:q4_0
   ```

2. 同時実行数を制限

3. 使用後にモデルをアンロード：
   ```bash
   docker exec ollama ollama stop llava-llama3
   ```

## その他

### Open WebUIにアクセスできない

**症状**:
http://localhost:8080 にアクセスできない。

**解決方法**:

1. コンテナが起動しているか確認：
   ```bash
   docker ps | grep open-webui
   ```

2. ログを確認：
   ```bash
   docker logs open-webui
   ```

3. ブラウザのキャッシュをクリア

### ログの確認方法

トラブルシューティングの基本：

```bash
# Ollamaコンテナのログ
docker logs ollama

# Open WebUIのログ
docker logs open-webui

# リアルタイムでログを監視
docker logs -f ollama
```

## サポート

上記の方法で解決しない場合：

1. **GitHub Issues**: https://github.com/ollama/ollama/issues
2. **Ollama Discord**: https://discord.gg/ollama
3. **ドキュメント**: https://github.com/ollama/ollama/tree/main/docs

## 参考リンク

- [Ollama公式ドキュメント](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [Docker Compose ドキュメント](https://docs.docker.com/compose/)
- [uv ドキュメント](https://github.com/astral-sh/uv)
