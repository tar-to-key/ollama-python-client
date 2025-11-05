import ollama
from ollama import Client
import sys
from pathlib import Path


def analyze_image(client: Client, model: str, image_path: str, prompt: str = "この画像について詳しく説明してください。") -> str:
    """画像を解析してAIからの説明を取得"""
    # 画像ファイルの存在確認
    if not Path(image_path).exists():
        raise FileNotFoundError(f"画像ファイルが見つかりません: {image_path}")

    # 画像を読み込んでバイト列として渡す
    with open(image_path, "rb") as f:
        image_bytes = f.read()

    # LLaVAモデルで画像解析
    response = client.chat(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt,
                "images": [image_bytes]
            },
        ],
    )

    return response["message"]["content"]


def analyze_image_streaming(client: Client, model: str, image_path: str, prompt: str = "この画像について詳しく説明してください。"):
    """ストリーミング形式で画像解析結果を表示"""
    # 画像ファイルの存在確認
    if not Path(image_path).exists():
        raise FileNotFoundError(f"画像ファイルが見つかりません: {image_path}")

    # 画像を読み込んでバイト列として渡す
    with open(image_path, "rb") as f:
        image_bytes = f.read()

    # ストリーミングで画像解析
    stream = client.chat(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt,
                "images": [image_bytes]
            },
        ],
        stream=True,
    )

    print("\n応答: ", end="", flush=True)
    for chunk in stream:
        print(chunk["message"]["content"], end="", flush=True)
    print()  # 改行


def list_vision_models(client: Client) -> list:
    """ビジョン対応モデルの一覧を取得"""
    models = client.list()
    # LLaVAなどのビジョンモデルを抽出
    vision_keywords = ["llava", "vision", "clip", "bakllava"]
    vision_models = [
        model["name"] for model in models["models"]
        if any(keyword in model["name"].lower() for keyword in vision_keywords)
    ]
    return vision_models


def main():
    if len(sys.argv) < 2:
        print("使い方: python image_ana.py <画像ファイルパス> [質問]")
        print("\n例:")
        print("  python image_ana.py image.jpg")
        print("  python image_ana.py image.jpg \"この画像には何が写っていますか?\"")
        sys.exit(1)

    image_path = sys.argv[1]
    prompt = sys.argv[2] if len(sys.argv) > 2 else "この画像について詳しく説明してください。"

    try:
        # Ollamaクライアント初期化
        client = Client(base_url="http://localhost:11434")

        # ビジョンモデル一覧を取得
        vision_models = list_vision_models(client)

        if not vision_models:
            print("\nエラー: ビジョンモデルが見つかりません。")
            print("LLaVAモデルをダウンロードしてください:")
            print("  詳細はREADME.mdを参照してください")
            sys.exit(1)

        print(f"\n利用可能なビジョンモデル: {vision_models}")

        # 最初のビジョンモデルを使用
        model = vision_models[0]
        print(f"\nモデル \"{model}\" で画像を解析中...")
        print(f"画像: {image_path}")
        print(f"質問: {prompt}")

        # ストリーミング形式で解析（リアルタイム表示）
        analyze_image_streaming(client, model, image_path, prompt)

    except FileNotFoundError as e:
        print(f"\nエラー: {e}")
        sys.exit(1)
    except ollama.ResponseError as e:
        print(f"\nOllama APIエラー: {e}")
        print("Ollamaが起動していることを確認してください。")
        print("docker compose up -d")
        sys.exit(1)
    except Exception as e:
        print(f"\nエラー: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

