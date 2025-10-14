---
name: Pull Request
about: やり投げ青春譚プロジェクトのPRテンプレート
title: '[種別] 変更内容の簡潔な説明'
labels: ''
assignees: ''
---

## 📋 概要 (Overview)

<!-- この PR で何を変更したか、簡潔に説明してください -->


## 🎯 変更の目的 (Purpose)

<!-- なぜこの変更が必要だったのか、背景や動機を説明してください -->


## 📝 変更内容 (Changes)

### シーン関連 (Scenes)
<!-- 新規追加・修正したシーンファイル -->
- [ ] `scenes/SCN-XXXX.md` - 
- [ ] コマ数: X コマ
- [ ] 台詞数: X 行
- [ ] 技術メモ: 

### プロット・設定関連 (Story)
<!-- ストーリー、キャラクター設定の変更 -->
- [ ] `story/02_plot.md` - 
- [ ] `story/03_characters.yaml` - 
- [ ] 新キャラクター追加: 
- [ ] 伏線追加/回収: 

### LaTeX 原稿関連 (LaTeX)
<!-- LaTeX 原稿、数式、マクロの変更 -->
- [ ] `src/manuscript.tex` - 
- [ ] `src/macros.tex` - 
- [ ] 章/節の追加・修正: 
- [ ] 新規マクロ定義: 

### アート制作物 (Art Assets)
<!-- Blender, Krita, 背景等の追加・更新 -->
- [ ] Blender ポーズ: `art/poses/` - 
- [ ] Krita 作業ファイル: `art/krita/` - 
- [ ] 背景素材: `art/backgrounds/` - 
- [ ] ControlNet 入力: `art/controlnet_inputs/` - 

### ドキュメント (Documentation)
<!-- Quarto, README, 技術ドキュメントの変更 -->
- [ ] `index.qmd` - 
- [ ] `src/chapters/*.qmd` - 
- [ ] `README.md` - 

### CI/CD・設定 (Configuration)
<!-- ビルド設定、ワークフロー、環境設定の変更 -->
- [ ] `.github/workflows/build.yml` - 
- [ ] `.vscode/tasks.json` - 
- [ ] `_quarto.yml` - 
- [ ] 依存関係の追加: 


## 📖 読者体験への影響 (Reader Impact)

<!-- この変更が読者にどのような影響を与えるか -->

### ストーリーへの影響
- [ ] ストーリーの流れが改善される
- [ ] キャラクターの深みが増す
- [ ] 伏線が明確になる
- [ ] 影響なし

### 技術解説への影響
- [ ] 数式の理解がしやすくなる
- [ ] 図解が追加/改善される
- [ ] 物理的な正確性が向上する
- [ ] 影響なし

### ビジュアルへの影響
- [ ] シーンの視覚的魅力が向上
- [ ] キャラクターポーズが自然になる
- [ ] 背景の質が向上
- [ ] 影響なし


## 🔬 数式変更チェックリスト (Math Changes Checklist)

<!-- 数式を変更した場合のみ記入 -->

- [ ] **数式の物理的正確性を確認**
  - [ ] 次元解析（単位の整合性）が正しい
  - [ ] 数値の桁数が適切（有効数字）
  - [ ] 参考文献と照合済み
  
- [ ] **記号の一貫性を確認**
  - [ ] `macros.tex` のマクロを使用
  - [ ] 同じ物理量には同じ記号を使用
  - [ ] 変数の定義を明記
  
- [ ] **表示の正確性を確認**
  - [ ] LaTeX PDF でレンダリング確認済み
  - [ ] Quarto HTML でレンダリング確認済み
  - [ ] 数式番号・相互参照が正しい
  
- [ ] **関連箇所の更新**
  - [ ] 本文中の説明文を更新
  - [ ] 図表のキャプションを更新
  - [ ] 脚注・参考文献を更新


## 🖼️ スクリーンショット/レンダリング結果 (Screenshots)

<!-- ビジュアルな変更がある場合、画像を貼り付けてください -->

### Before（変更前）
<!-- スクリーンショットをここに貼り付け -->


### After（変更後）
<!-- スクリーンショットをここに貼り付け -->


### レンダリング例（該当する場合）
<!-- Blender レンダリング、Quarto HTML プレビュー等 -->



## 🔗 関連 Issue/PR (Related Issues/PRs)

<!-- 関連する Issue や PR があれば記載 -->

- Closes #
- Related to #


## ✅ チェックリスト (Checklist)

### 基本チェック
- [ ] コードの lint/format チェックをパス（pre-commit）
- [ ] コミットメッセージが `.gitmessage` の形式に従っている
- [ ] ローカルでビルドが成功することを確認

### ドキュメント
- [ ] 変更内容を README やドキュメントに反映
- [ ] 技術メモを適切に記載

### テスト
- [ ] LaTeX ビルドが成功（`make tex`）
- [ ] Quarto HTML ビルドが成功（`make html`）
- [ ] Quarto PDF ビルドが成功（`make pdf`）※オプション

### Git LFS
- [ ] 大容量ファイル（画像/動画/Blender/Krita）は LFS で追跡
- [ ] `.gitattributes` が正しく設定されている


## 💬 レビュアーへの注意事項 (Notes for Reviewers)

<!-- レビュアーに特に見てほしい点、懸念点などがあれば記載 -->


## 📚 参考資料 (References)

<!-- 参考にした文献、URL、論文等があれば記載 -->

- 
- 


---

**PR の種別ラベルを付けてください:**
- `[scene]` - シーン関連
- `[plot]` - プロット関連
- `[latex]` - LaTeX 原稿関連
- `[art]` - アート制作物関連
- `[quarto]` - Quarto ドキュメント関連
- `[ci]` - CI/CD 関連
- `[docs]` - ドキュメント関連
- `[config]` - 設定ファイル関連
- `[fix]` - バグ修正
- `[chore]` - その他雑務
