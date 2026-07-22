# Docker 社内勉強会

## 概要

VMwareとの違いを軸にDockerの概念を学び、実際の開発現場での活用イメージを身につける勉強会です。

## カリキュラム

| 回 | テーマ | フォルダ |
|---|---|---|
| 第1回 | Docker基礎（コンテナの概念・基本操作） | [session1-basics](./session1-basics/) |
| 第2回 | Dockerfile（イメージの作り方） | [session2-dockerfile](./session2-dockerfile/) |
| 第3回 | Docker Compose（複数コンテナ連携・DB接続） | [session3-compose](./session3-compose/) |
| 第4回 | Ollama / Open WebUI（ローカルLLM） | [session4-ollama](./session4-ollama/) |
| 第5回 | AnythingLLM / RAG | [session5-rag](./session5-rag/) |

## 環境について

本勉強会は **GitHub Codespaces** を使用します。  
Docker Desktop のインストールは不要です。

### 起動手順

1. 本リポジトリを GitHub で開く
2. 「Code」ボタン → 「Codespaces」タブ → 「Create codespace on main」
3. VSCode がブラウザで起動するまで待つ（初回1〜2分）
4. ターミナルで以下を実行して確認

```bash
docker version
docker run hello-world
```

## 各回の進め方

```
00:00-00:10  前回振り返り・今日のゴール説明
00:10-00:40  座学（概念パート）
00:40-01:50  ハンズオン
01:50-02:00  質疑応答・次回予告
```