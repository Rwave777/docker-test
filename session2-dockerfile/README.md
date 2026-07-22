# 第2回：Dockerfile

## 今日のゴール

- Dockerfileの基本構文を理解する
- 自分でイメージをビルドできる
- Pythonアプリ入りのイメージを作れる

---

## 座学：Dockerfileとは（20分）

### イメージの作り方

第1回では Docker Hub からイメージをダウンロードして使いました。  
Dockerfileを使うと**自分オリジナルのイメージ**を作れます。

```
Docker Hub のイメージ（ベース）
    ↓ Dockerfile で「追加の手順」を定義
自分のイメージ（カスタム）
    ↓ docker build
コンテナとして起動
```

### VMwareで例えると

```
VMware：OSをインストール後、手動でソフトをインストール・設定
Dockerfile：その手順を「ファイルに書いておく」もの
```

一度Dockerfileを書いておけば、同じ環境を何度でも・誰でも再現できます。

### Dockerfileの基本構文

```dockerfile
FROM python:3.11          # ベースイメージの指定
WORKDIR /app              # 作業ディレクトリの指定
COPY . .                  # ホストのファイルをコンテナにコピー
RUN pip install -r requirements.txt  # ビルド時に実行するコマンド
CMD ["python", "main.py"] # コンテナ起動時に実行するコマンド
```

| 命令 | 意味 |
|---|---|
| `FROM` | ベースとなるイメージを指定（必ず最初に書く） |
| `WORKDIR` | 作業ディレクトリを指定（なければ自動作成） |
| `COPY` | ホストのファイルをイメージにコピー |
| `RUN` | ビルド時にコマンドを実行（ライブラリのインストールなど） |
| `CMD` | コンテナ起動時に実行するコマンド |

### RUN と CMD の違い

```
RUN  → イメージを作る時に実行（1回だけ）
CMD  → コンテナを起動するたびに実行
```

---

## ハンズオン①：はじめてのDockerfile（20分）

### ファイル構成

```
session2-dockerfile/
├── Dockerfile
├── main.py
└── requirements.txt
```

### main.py

```python
print("Hello from my Docker image!")
```

### requirements.txt

```
# 今回は空でOK
```

### Dockerfile

```dockerfile
FROM python:3.11
WORKDIR /app
COPY . .
CMD ["python", "main.py"]
```

### ビルドして実行

```bash
# カレント移動
cd session2-dockerfile

# イメージをビルド
docker build -t my-python-app .

# イメージ一覧で確認
docker images

# コンテナとして起動
docker run my-python-app
```

**確認ポイント**：`Hello from my Docker image!` が表示されれば成功

---

## ハンズオン②：ライブラリを追加したイメージ（20分）

### requirements.txt を更新

```
requests==2.31.0
```

### main.py を更新

```python
import requests

response = requests.get("https://httpbin.org/get")
print(f"ステータスコード: {response.status_code}")
print("通信成功！")
```

### Dockerfile（RUN を追加）

```dockerfile
FROM python:3.11
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "main.py"]
```

### ビルドして実行

```bash
# タグをつけて再ビルド
docker build -t my-python-app:v2 .

# 実行
docker run my-python-app:v2
```

**確認ポイント**：ステータスコード200が表示されれば成功

---

## ハンズオン③：レイヤーを意識する（10分）

```bash
# ビルドログをよく見てみる
docker build -t my-python-app:v3 .
```

```
Step 1/4 : FROM python:3.11    ← レイヤー①
Step 2/4 : WORKDIR /app        ← レイヤー②
Step 3/4 : COPY . .            ← レイヤー③
Step 4/4 : RUN pip install ... ← レイヤー④
```

Dockerfileの命令1行ごとに**レイヤー（層）**が作られます。  
一度ビルドしたレイヤーはキャッシュされるので、変更のあった行以降だけ再ビルドされます。

```
# main.pyだけ変更して再ビルドすると：
Step 1/4 : FROM python:3.11    → キャッシュ使用（速い）
Step 2/4 : WORKDIR /app        → キャッシュ使用（速い）
Step 3/4 : COPY . .            → 変更あり（再ビルド）
Step 4/4 : RUN pip install ... → 再ビルド
```

**ポイント**：変更頻度の低い命令を上に書くとビルドが速くなる

---

## 本日のまとめ

| 覚えること | 内容 |
|---|---|
| Dockerfile | イメージの作り方を書いたファイル |
| `FROM` | ベースイメージの指定 |
| `COPY` | ファイルをイメージにコピー |
| `RUN` | ビルド時にコマンド実行 |
| `CMD` | コンテナ起動時にコマンド実行 |
| `docker build -t 名前 .` | イメージをビルド |
| レイヤー | 命令1行ごとにキャッシュされる層 |

## 次回予告

**第3回：Docker Compose**  
複数のコンテナを連携させます。  
PythonアプリからDBに接続する構成を実際に動かしてみましょう。