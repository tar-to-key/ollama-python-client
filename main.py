import ollama
from ollama import Client
import sys


def chat_with_ollama(client: Client, model: str, message: str) -> str:
    """Ollama APIにチャットリクエストを送信"""
    response = client.chat(
        model=model,
        messages=[
            {
                'role': 'user',
                'content': message,
            },
        ],
    )
    return response['message']['content']


def chat_with_streaming(client: Client, model: str, message: str):
    """ストリーミング形式でチャット応答を受け取る"""
    stream = client.chat(
        model=model,
        messages=[
            {
                'role': 'user',
                'content': message,
            },
        ],
        stream=True,
    )

    print("\n応答: ", end='', flush=True)
    for chunk in stream:
        print(chunk['message']['content'], end='', flush=True)
    print()  # 改行


def list_models(client: Client) -> list:
    """インストール済みモデルの一覧を取得"""
    models = client.list()
    return [model['name'] for model in models['models']]


def main():
    print("Hello from ollama!")

    # コマンドライン引数からメッセージを取得
    if len(sys.argv) > 1:
        message = ' '.join(sys.argv[1:])
    else:
        message = "こんにちは！簡単に自己紹介してください。"
        print(f"\n使用方法: python main.py <メッセージ>")
        print(f"デフォルトメッセージを使用します: '{message}'")

    # Ollamaクライアントを初期化
    try:
        client = Client(base_url='http://localhost:11434')

        # モデル一覧を取得
        models = list_models(client)
        print(f"\n利用可能なモデル: {models}")

        if models:
            model = models[0]
            print(f"\nモデル '{model}' でチャットを開始...")
            print(f"メッセージ: {message}")

            # 通常のチャット
            result = chat_with_ollama(client, model, message)
            print(f"\n応答:\n{result}")

            # ストリーミングチャット（コメントアウト）
            # print("\n--- ストリーミングモード ---")
            # chat_with_streaming(client, model, message)

        else:
            print("\n利用可能なモデルがありません。")
            print("モデルをダウンロードしてください:")
            print("  docker exec -it ollama ollama pull llama3.2")

    except ollama.ResponseError as e:
        print(f"\nOllama APIエラー: {e}")
        print("Ollamaが起動していることを確認してください。")
    except Exception as e:
        print(f"\nエラー: {e}")
        print("docker compose up -d でOllamaを起動してください。")


if __name__ == "__main__":
    main()
