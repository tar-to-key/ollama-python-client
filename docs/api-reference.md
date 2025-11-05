# API リファレンス

Ollama Python Clientで提供される関数のAPI仕様です。

## main.py - テキストチャット関数

### chat_with_ollama

```python
def chat_with_ollama(client: Client, model: str, message: str) -> str
```

Ollama APIにチャットリクエストを送信します。

**パラメータ**:
- `client` (Client): Ollamaクライアントインスタンス
- `model` (str): 使用するモデル名（例: "llama3.2", "mistral"）
- `message` (str): ユーザーメッセージ

**戻り値**:
- `str`: AIからの応答テキスト

**例外**:
- `ollama.ResponseError`: Ollama APIエラー
- `ConnectionError`: 接続エラー

**使用例**:
```python
from ollama import Client

client = Client(base_url='http://localhost:11434')
response = chat_with_ollama(client, 'llama3.2', 'こんにちは！')
print(response)
```

---

### chat_with_streaming

```python
def chat_with_streaming(client: Client, model: str, message: str) -> None
```

ストリーミング形式でチャット応答を受け取ります。リアルタイムで応答が表示されます。

**パラメータ**:
- `client` (Client): Ollamaクライアントインスタンス
- `model` (str): 使用するモデル名
- `message` (str): ユーザーメッセージ

**戻り値**:
- なし（標準出力に直接表示）

**使用例**:
```python
chat_with_streaming(client, 'llama3.2', 'Pythonについて教えて')
# 応答がリアルタイムで表示される
```

---

### list_models

```python
def list_models(client: Client) -> list
```

インストール済みモデルの一覧を取得します。

**パラメータ**:
- `client` (Client): Ollamaクライアントインスタンス

**戻り値**:
- `list`: モデル名のリスト

**使用例**:
```python
models = list_models(client)
print(f"利用可能なモデル: {models}")
# 出力: ['llama3.2:latest', 'mistral:latest', 'llava-llama3:latest']
```

---

## image_ana.py - 画像解析関数

### analyze_image

```python
def analyze_image(
    client: Client,
    model: str,
    image_path: str,
    prompt: str = "この画像について詳しく説明してください。"
) -> str
```

画像を解析してAIからの説明を取得します。

**パラメータ**:
- `client` (Client): Ollamaクライアントインスタンス
- `model` (str): 使用するビジョンモデル名（例: "llava-llama3"）
- `image_path` (str): 画像ファイルのパス（絶対パスまたは相対パス）
- `prompt` (str, optional): 画像に対する質問。デフォルト: "この画像について詳しく説明してください。"

**戻り値**:
- `str`: AIからの画像説明テキスト

**例外**:
- `FileNotFoundError`: 画像ファイルが見つからない
- `ollama.ResponseError`: Ollama APIエラー

**使用例**:
```python
from ollama import Client

client = Client(base_url='http://localhost:11434')

# 基本的な使い方
description = analyze_image(client, 'llava-llama3', 'photo.jpg')
print(description)

# カスタムプロンプト
description = analyze_image(
    client,
    'llava-llama3',
    'diagram.png',
    "この図の構造を日本語で説明してください。"
)
print(description)
```

---

### analyze_image_streaming

```python
def analyze_image_streaming(
    client: Client,
    model: str,
    image_path: str,
    prompt: str = "この画像について詳しく説明してください。"
) -> None
```

ストリーミング形式で画像解析結果を表示します。リアルタイムで応答が表示されます。

**パラメータ**:
- `client` (Client): Ollamaクライアントインスタンス
- `model` (str): 使用するビジョンモデル名
- `image_path` (str): 画像ファイルのパス
- `prompt` (str, optional): 画像に対する質問

**戻り値**:
- なし（標準出力に直接表示）

**例外**:
- `FileNotFoundError`: 画像ファイルが見つからない
- `ollama.ResponseError`: Ollama APIエラー

**使用例**:
```python
# リアルタイムで解析結果を表示
analyze_image_streaming(client, 'llava-llama3', 'landscape.jpg')
# 応答: この画像は美しい自然の風景を...（リアルタイム表示）
```

---

### list_vision_models

```python
def list_vision_models(client: Client) -> list
```

ビジョン対応モデルの一覧を取得します。

**パラメータ**:
- `client` (Client): Ollamaクライアントインスタンス

**戻り値**:
- `list`: ビジョンモデル名のリスト

**検出キーワード**:
以下のキーワードを含むモデルが検出されます：
- `llava`
- `vision`
- `clip`
- `bakllava`

**使用例**:
```python
vision_models = list_vision_models(client)
print(f"利用可能なビジョンモデル: {vision_models}")
# 出力: ['llava-llama3:latest', 'bakllava:latest']
```

---

## Ollama Client

### Client

```python
from ollama import Client

client = Client(base_url='http://localhost:11434')
```

Ollamaクライアントインスタンスを作成します。

**パラメータ**:
- `base_url` (str): Ollama APIのベースURL。デフォルト: "http://localhost:11434"

**メソッド**:
- `chat()`: チャット処理を実行
- `list()`: モデル一覧を取得
- `pull()`: モデルをダウンロード
- `push()`: モデルをアップロード
- `create()`: カスタムモデルを作成
- `delete()`: モデルを削除

---

## エラーハンドリング

### 推奨されるエラーハンドリングパターン

```python
import ollama
from ollama import Client
from pathlib import Path

def safe_image_analysis(image_path: str, prompt: str = None):
    """安全な画像解析の実装例"""
    try:
        # クライアント初期化
        client = Client(base_url='http://localhost:11434')

        # 画像ファイルの存在確認
        if not Path(image_path).exists():
            return {
                'success': False,
                'error': 'FileNotFoundError',
                'message': f'画像ファイルが見つかりません: {image_path}'
            }

        # ビジョンモデルの確認
        vision_models = list_vision_models(client)
        if not vision_models:
            return {
                'success': False,
                'error': 'NoVisionModel',
                'message': 'ビジョンモデルが見つかりません'
            }

        # 画像解析実行
        model = vision_models[0]
        result = analyze_image(
            client,
            model,
            image_path,
            prompt or "この画像について説明してください。"
        )

        return {
            'success': True,
            'model': model,
            'result': result
        }

    except ollama.ResponseError as e:
        return {
            'success': False,
            'error': 'OllamaAPIError',
            'message': str(e)
        }
    except Exception as e:
        return {
            'success': False,
            'error': 'UnexpectedError',
            'message': str(e)
        }
```

---

## コマンドラインインターフェース

### main.py

```bash
uv run python main.py
```

テキストチャット機能を実行します。

**動作**:
1. 利用可能なモデルの一覧を表示
2. 最初のモデルでチャットを実行
3. AIからの応答を表示

---

### image_ana.py

```bash
uv run python image_ana.py <画像ファイルパス> [質問]
```

画像解析機能を実行します。

**引数**:
- `画像ファイルパス` (必須): 解析する画像ファイルのパス
- `質問` (オプション): 画像に対する質問。省略時はデフォルトプロンプトを使用

**終了コード**:
- `0`: 正常終了
- `1`: エラー終了

**使用例**:
```bash
# 基本的な使い方
uv run python image_ana.py photo.jpg

# 質問を指定
uv run python image_ana.py diagram.png "この図の構造を説明してください"

# 結果をファイルに保存
uv run python image_ana.py landscape.jpg > result.txt
```

---

## パフォーマンスに関する注意事項

### モデルの初回読み込み

初回実行時はモデルがメモリに読み込まれるため、5-10秒程度かかります。2回目以降は高速化されます。

### ストリーミング vs 非ストリーミング

- **ストリーミング**: リアルタイム表示、ユーザー体験向上
- **非ストリーミング**: 完全な応答を一度に取得、プログラム処理向け

### メモリ使用量

- **テキストモデル (7B)**: 約4-8GB
- **ビジョンモデル (8B)**: 約6-10GB
- **量子化モデル (int4)**: 約50%削減

---

## 参考リンク

- [Ollama Python ライブラリ](https://github.com/ollama/ollama-python)
- [Ollama API ドキュメント](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [LLaVA モデル情報](https://llava-vl.github.io/)
