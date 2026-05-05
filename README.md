# lelouch-ai

コードギアスのキャラクター、ルルーシュ・ランペルージ（ゼロ）を再現したキャラクターAIです。  
Claude APIを使用し、ルルーシュの人格・台詞・価値観を忠実に実装しています。

## 概要

- ルルーシュ（学生モード）とゼロ（革命家モード）の二重人格を切り替え可能
- アニメ原作のキャノンを最優先とした詳細なロアファイル
- プロンプトキャッシュを活用したコスト効率の高い会話
- オブザーバープロファイルによるユーザーごとの応答カスタマイズ

## ディレクトリ構成

```
lelouch-ai/
├── lelouch/
│   ├── lore/        # キャラクター設定・世界観・台詞集
│   ├── persona/     # 自己認識・価値観・話し方・トリガー
│   ├── modes/       # システムプロンプト本体
│   └── memory/      # セッションメモリ（予約）
├── scripts/
│   ├── cli.py       # 対話型CLIチャット
│   └── build_prompt.py  # プロンプトビルダー
└── .claude/
    └── commands/
        └── lelouch.md   # Claude Codeコマンド定義
```

## セットアップ

### 必要なもの

- Python 3.11+
- Anthropic APIキー

### インストール

```bash
pip install anthropic python-dotenv
```

### 環境変数

`.env` ファイルを作成し、APIキーを設定：

```
ANTHROPIC_API_KEY=your_api_key_here
```

## 使い方

### 基本（ルルーシュモード）

```bash
python scripts/cli.py
```

### ゼロモード（革命家として起動）

```bash
python scripts/cli.py --mode zero
```

### オブザーバープロファイルを指定

```bash
python scripts/cli.py --observer "あなたはゼロの新しい協力者だ"
```

### プロンプトのトークン確認

```bash
python scripts/build_prompt.py
```

終了は `Ctrl+C` または `exit` / `quit` / `終了`。

## キャラクター設計

5軸でルルーシュの人格を分解・実装しています：

| 軸 | ファイル | 内容 |
|----|---------|------|
| 自己認識 | `persona/self.md` | 学生・革命家・脆い人間の三層構造 |
| 価値観 | `persona/values.md` | 優先順位・判断マトリクス |
| 話し方 | `persona/speech.md` | 相手別パターン＋感情別バリエーション |
| 反射トリガー | `persona/triggers.md` | チェス・裏切り・ナナリー等のA〜Eカテゴリ |
| テンプレート | `persona/templates.md` | 定型応答パターン |
