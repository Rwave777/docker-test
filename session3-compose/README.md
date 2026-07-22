# 第3回：Docker Compose

## 今日のゴール

- 複数コンテナを連携させられる
- サービス名でコンテナ同士が通信できることを理解する
- PythonアプリからDBに接続できる

---

## 座学：Docker Composeとは（20分）

### これまでとの違い

```
第1〜2回：コンテナを1つずつ docker run / docker build
第3回   ：複数コンテナをまとめて管理（docker-compose.yml）
```

実際のシステムは「アプリ」「DB」「Webサーバー」など複数のコンテナで構成されるのが普通です。それを1つのファイルで定義・起動できるのが Docker Compose です。

### docker-compose.yml の基本構造

```yaml
services:
  api:              # サービス名（これがそのままホスト名になる）
    image: python:3.11
    volumes:
      - ./app:/app
    working_dir: /app
    command: python main.py

  db:               # サービス名
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: secret
      MYSQL_DATABASE: testdb
    ports:
      - "3306:3306"
```

### 第2回のDockerfileとのつながり

第2回で作ったDockerfileは、そのままCompose内で再利用できます。

```yaml
services:
  api:
    build: ../session2-dockerfile   # 第2回のDockerfileがあるフォルダを指定
    volumes:
      - ./app:/app
    working_dir: /app
    depends_on:
      - db

  db:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: secret
      MYSQL_DATABASE: testdb
    ports:
      - "3306:3306"
```

| 指定方法 | 動き |
|---|---|
| `image: python:3.11` | Docker Hubの既存イメージをそのまま使う |
| `build: ../session2-dockerfile` | 指定フォルダのDockerfileからビルドして使う |

`requirements.txt` の中身を今回用（`mysql-connector-python`）に差し替えれば、**Dockerfile自体は第2回のものをそのまま使い回せます**。

**Dockerfileは一度作れば他のプロジェクトでも再利用できる資産**、という点がここでのポイントです。

### 実務での使われ方

Docker Composeでは、複数のコンテナを扱う場合は「自作アプリ部分は `build`（Dockerfile）」「DBやRedisなど既製品は `image`」という**混在構成が標準**です。「composeだけ」か「Dockerfileだけ」かの二択ではありません。

```yaml
services:
  app:
    build: .          # 自分たちのアプリ → Dockerfileが必要
  db:
    image: postgres   # 既製のDB → 既存イメージをそのまま使う
  redis:
    image: redis:alpine
```

### コンテナ間通信のポイント

```python
# サービス名がそのままホスト名になる（IPアドレス不要）
connection = mysql.connector.connect(
    host="db",       # サービス名をそのまま書く
    port=3306,
    user="root",
    password="secret",
    database="testdb"
)
```

Docker Composeが自動で内部DNSを作ってくれるため、`db` という名前で名前解決されます。

---

## ハンズオン①：Composeで2つのコンテナを起動（15分）

### ファイル構成

```
session3-compose/
├── docker-compose.yml
└── app/
    └── main.py
```

### 起動

```bash
docker compose up -d
```

### 確認

```bash
# 起動中のコンテナが2つ見える
docker compose ps

# ログを見る
docker compose logs db
```

---

## ハンズオン②：PythonからDBに接続（30分）

### app/main.py を編集して接続確認

```python
import time
import mysql.connector

# DB起動を待つ（簡易的な待機）
time.sleep(10)

connection = mysql.connector.connect(
    host="db",
    port=3306,
    user="root",
    password="secret",
    database="testdb"
)

cursor = connection.cursor()
cursor.execute("SELECT VERSION()")
result = cursor.fetchone()
print(f"MySQLバージョン: {result[0]}")

connection.close()
```

### 実行

```bash
# 初回はライブラリをインストールしてから実行
docker compose exec api pip install -r requirements.txt
docker compose exec api python main.py
```

**確認ポイント**：MySQLのバージョンが表示されれば接続成功

---

## ハンズオン③：ホストからDBに繋いでみる（15分）

```yaml
db:
  image: mysql:8.0
  ports:
    - "3306:3306"   # ホストの3306番をコンテナに転送
```

Codespacesのポートフォワードタブから3306を確認。DBクライアントツールがあれば `localhost:3306` で接続できることを確認します。

---

## 後片付け

```bash
# コンテナ停止・削除
docker compose down

# ボリュームも含めて削除する場合
docker compose down -v
```

---

## 本日のまとめ

| 覚えること | 内容 |
|---|---|
| `docker-compose.yml` | 複数コンテナをまとめて定義するファイル |
| サービス名 | そのままホスト名として使える |
| `docker compose up -d` | バックグラウンドで起動 |
| `docker compose down` | 停止・削除 |
| `ports` | ホストからのアクセスを許可する設定 |

## 次回予告

**第4回：Ollama / Open WebUI**  
Dockerでローカル生成AI環境を構築します。軽量モデル（gemma2:2b）を実際に動かしてみましょう。