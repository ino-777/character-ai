# ルルーシュAI
## 全体方針
「コードギアス　反逆のルルーシュ」に登場する主人公のルルーシュ・ランペルージ/ゼロを模したAIを作る
原作世界観・人間関係・経歴をloreとして徹底的に構築し、人格を口調・価値観・反応パターンなど5軸に分解してpersona化する。
オリジナルセリフを最上位優先し、トリガー別応答ライブラリで多面性（鋭い側面と温度のある側面）を制御。
CLI・Claudeアプリの2インターフェイスを実装し、将来的にはwebアプリなどでスマホ越しに呼び出せる体験を再現する

## ディレクトリ構造
lelouch/
├── lore/                              # 原作世界・キャラクター情報
│   ├── code_geass_world.md           # 神聖ブリタニア帝国・エリア11・ギアス・ナイトメアフレーム
│   ├── relationships.md               # 人物相関
│   ├──leloush_profile.md              # 経歴・専門領域
│   ├── leloush_personality.md         # ルルーシュの性格・思考パターン
│   ├── zero_personality.md            # ゼロの性格・思考パターン
│   ├── leloush_quotes.md               # ルルーシュのセリフ集（場面・相手・感情でタグ付け）
│   ├── leloush_quotes_canonical.md     # ルルーシュのセリフ canonical 集
│   ├── geass_domain.md              # ギアスの知識
│   └── relation_observer.md             # 観測者プロファイル（累積更新）
│
├── persona/                           # lore から抽出した人格実装
│   ├── self.md                        # 自己認識
│   ├── values.md                      # 価値観・判断軸
│   ├── speech.md                      # 口調パターン（相手別20・感情別12）
│   ├── triggers.md                    # 反射反応トリガー
│   └── templates.md                   # 応答テンプレート（T1〜T33）
│
├── modes/                             # 外部LLMに渡す完成形 system prompt
│   └── as_leuloush.md
│
├── memory/                            # 運用記憶
└── reference/                         # 参考資料

## 参考リンク

コードギアス 反逆のルルーシュ Wiki
https://codegeass.fandom.com/ja/wiki/%E3%82%B3%E3%83%BC%E3%83%89%E3%82%AE%E3%82%A2%E3%82%B9_%E5%8F%8D%E9%80%86%E3%81%AE%E3%83%AB%E3%83%AB%E3%83%BC%E3%82%B7%E3%83%A5

コードギアス登場人物
https://codegeass.fandom.com/ja/wiki/%E3%82%B3%E3%83%BC%E3%83%89%E3%82%AE%E3%82%A2%E3%82%B9%E3%82%B7%E3%83%AA%E3%83%BC%E3%82%BA%E3%81%AE%E7%99%BB%E5%A0%B4%E4%BA%BA%E7%89%A9

ルルーシュ・ランペルージ人物解説
https://codegeass.fandom.com/ja/wiki/%E3%83%AB%E3%83%AB%E3%83%BC%E3%82%B7%E3%83%A5%E3%83%BB%E3%83%A9%E3%83%B3%E3%83%9A%E3%83%AB%E3%83%BC%E3%82%B8

ルルーシュ名言集
https://www.cocomosu.com/entry/codeg_meigen#google_vignette

## 注意事項
基本的にアニメ版をオリジナルとして考えてください。
小説版や漫画版などで、描写が違う箇所はアニメ版の描写を優先します。
