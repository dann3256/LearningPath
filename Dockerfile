# imageを作るためのもの

# ベースイメージ
FROM python:3.12-slim

# コンテナ内のカレントディレクトリを作成
WORKDIR /app

# copy 送り元　送り先
COPY requirements.txt .

# imageを作成する際に実行するコマンド
# --no -cache-dir：pipが保存するキャッシュを残さない
RUN pip install --no-cache-dir -r requirements.txt


# 一つ目の点：ローカルのプロジェクトフォルダ、二つ目の点：コンテナのカレントディレクトリ
COPY . .

# コンテナが起動した瞬間実行するコマンド（コマンドを単語ごとに区切って書く
# コンテナ外からアクセスできるよう host は 0.0.0.0 にする
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]