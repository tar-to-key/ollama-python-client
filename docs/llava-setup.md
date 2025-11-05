# LLaVA画像解析モデルのセットアップ

LLaVA (Large Language and Vision Assistant) は、画像認識と自然言語処理を組み合わせた強力なマルチモーダルAIモデルです。

## モデルの概要

- **モデル名**: LLaVA-Llama-3-8B-v1.1
- **量子化**: int4（メモリ効率化）
- **サイズ**: 約5.5GB
- **機能**: 画像認識、説明生成、視覚的質問応答

## セットアップ手順

### 1. モデルファイルのダウンロード

ホスト側で以下のコマンドを実行してモデルファイルをダウンロードします：

```bash
# モデルファイルをダウンロード (約5GB)
wget https://huggingface.co/xtuner/llava-llama-3-8b-v1_1-gguf/resolve/main/llava-llama-3-8b-v1_1-mmproj-f16.gguf
wget https://huggingface.co/xtuner/llava-llama-3-8b-v1_1-gguf/resolve/main/llava-llama-3-8b-v1_1-int4.gguf
wget -O OLLAMA_MODELFILE_INT4 https://huggingface.co/xtuner/llava-llama-3-8b-v1_1-gguf/resolve/main/OLLAMA_MODELFILE_INT4
```

**ダウンロードファイルの内訳**:
- `llava-llama-3-8b-v1_1-mmproj-f16.gguf` (596MB): ビジョンエンコーダのプロジェクション層
- `llava-llama-3-8b-v1_1-int4.gguf` (4.6GB): メイン言語モデル（int4量子化）
- `OLLAMA_MODELFILE_INT4` (497B): Ollamaモデル設定ファイル

### 2. Dockerコンテナへのコピー

ダウンロードしたファイルをOllamaコンテナにコピーします：

```bash
docker cp llava-llama-3-8b-v1_1-mmproj-f16.gguf ollama:/root/.ollama/
docker cp llava-llama-3-8b-v1_1-int4.gguf ollama:/root/.ollama/
docker cp OLLAMA_MODELFILE_INT4 ollama:/root/.ollama/
```

### 3. Ollamaモデルの作成

コンテナ内でOllamaモデルを作成します：

```bash
docker exec ollama ollama create llava-llama3 -f /root/.ollama/OLLAMA_MODELFILE_INT4
```

### 4. 動作確認

モデルが正しく作成されたか確認します：

```bash
docker exec ollama ollama list
```

出力に `llava-llama3:latest` が表示されればセットアップ完了です。

## 使用例

### 基本的な使い方

```bash
uv run python image_ana.py sample.jpg
```

### 質問を指定して解析

```bash
uv run python image_ana.py photo.jpg "この画像には何が写っていますか？"
```

### 英語で質問

```bash
uv run python image_ana.py diagram.png "What objects can you see in this image?"
```

## モデルの特徴

### 強み

- 高精度な画像認識
- 詳細な説明生成
- 視覚的質問応答に対応
- ストリーミング対応でリアルタイム表示

### 制限事項

- 英語で応答することが多い
- 日本語のプロンプトでも英語で返答される場合がある
- int4量子化により、完全精度モデルより若干精度が低下

## 日本語応答を得るためのヒント

1. **プロンプトを明示的に指定**:
   ```bash
   uv run python image_ana.py image.jpg "日本語で答えてください。この画像について説明してください。"
   ```

2. **質問を具体的に**:
   曖昧な質問より、具体的な質問の方が良い結果が得られます。

3. **結果の翻訳**:
   英語で得られた結果を別途翻訳する方法も有効です。

## トラブルシューティング

### モデルが見つからない

```text
エラー: ビジョンモデルが見つかりません。
```

→ 上記セットアップ手順を再度確認し、`ollama list` でモデルが登録されているか確認してください。

### メモリ不足

LLaVAモデルは約6GBのメモリを必要とします。Docker Desktopの場合、設定でメモリ割り当てを8GB以上に増やしてください。

### 応答が遅い

初回実行時はモデルの読み込みに時間がかかります。2回目以降は高速化されます。

## 参考リンク

- [LLaVA公式サイト](https://llava-vl.github.io/)
- [Hugging Faceモデルページ](https://huggingface.co/xtuner/llava-llama-3-8b-v1_1-gguf)
- [Ollama公式ドキュメント](https://github.com/ollama/ollama/blob/main/docs/api.md)
