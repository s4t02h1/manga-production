# 漫画制作環境 (Manga Production Environment)

[![Build Documentation](https://github.com/[username]/manga-production/actions/workflows/build.yml/badge.svg)](https://github.com/[username]/manga-production/actions/workflows/build.yml)

**原作小説 → イラスト → ネーム → 本作画 → 出力** までを統合管理する漫画制作環境です。

## 📚 オンラインドキュメント

🌐 **公開URL**: https://[username].github.io/manga-production/

GitHub Pages で自動公開されたドキュメントを閲覧できます（`main` ブランチへの push 時に自動更新）。

## 🎨 特徴

- **ストーリー管理**: Markdown/YAML でプロット、キャラクター設定を一元管理
- **シーン設計**: 1シーン=1MDファイル、コマ割り・台詞・演出指示を記述
- **3Dポーズ生成**: Blender でキャラクターポーズを作成し、作画の参考に
- **AI補助**: ControlNet (Stable Diffusion) で背景やエフェクト生成
- **作画管理**: Krita でネーム→下描き→ペン入れ→仕上げ
- **ドキュメント生成**: Quarto で統合ドキュメント、LaTeX (jlreq) でPDF原稿出力
- **Git LFS**: 画像・動画・PSD/Krita/Blenderファイルを効率的に管理

## 📂 プロジェクト構成

```
manga-production/
├── .vscode/              # VS Code設定（拡張機能、タスク）
├── story/                # ストーリー・キャラクター設定
│   ├── 00_outline.md     # 作品概要
│   ├── 02_plot.md        # プロット（三幕構成）
│   ├── 03_characters.yaml # キャラクター設定
│   └── 04_memo.md        # 制作メモ
├── scenes/               # シーンごとの詳細
│   └── 01-001_opening.md # 例: 第1話第1シーン
├── art/                  # アート制作物
│   ├── poses/            # Blenderポーズレンダリング
│   ├── controlnet_inputs/ # AI補助用入力画像
│   ├── renders/          # レンダリング済み画像
│   ├── krita/            # Krita作業ファイル (.kra)
│   └── backgrounds/      # 背景素材
├── blender/              # Blenderシーンファイル
├── src/
│   ├── chapters/         # 技術ドキュメント (Quarto)
│   └── manuscript.tex    # LaTeX原稿
├── refs/
│   └── references.bib    # BibTeX参考文献
├── build/                # 生成物出力先
├── _quarto.yml           # Quarto設定
├── index.qmd             # メインドキュメント
├── Makefile              # ビルド自動化
├── .gitignore
├── .gitattributes        # Git LFS設定
└── README.md
```

## 🚀 セットアップ

### 必須ツール

1. **Quarto**: https://quarto.org/docs/get-started/
2. **LuaLaTeX** (TeX Live または MiKTeX)
3. **Git LFS**: `git lfs install`
4. **Python 3.9+** (オプション: 自動化スクリプト用)
5. **Blender 3.6+** (3Dポーズ生成用)
6. **Krita** (作画用)

### インストール手順

```powershell
# リポジトリをクローン
git clone https://github.com/[username]/manga-production.git
cd manga-production

# Git LFS セットアップ
git lfs install
git lfs pull

# Python依存関係（オプション）
pip install pyyaml jupyter matplotlib

# pre-commit フックのインストール（推奨）
pip install pre-commit
pre-commit install

# Quartoプレビュー起動
quarto preview
```

### pre-commit フックについて

このプロジェクトでは、コミット前に自動チェックを行う **pre-commit** を使用しています。

**インストールされるフック:**
- ✅ `end-of-file-fixer` - ファイル末尾の空行を自動修正
- ✅ `trailing-whitespace` - 行末の空白を削除
- ✅ `markdownlint` - Markdown ファイルの品質チェック（MD013: 行長制限は無効化）
- ✅ `check-yaml` - YAML ファイルの構文チェック
- ✅ `check-added-large-files` - 大容量ファイルの誤コミット防止（10MB以上）
- ✅ `black` - Python コードの自動フォーマット
- ✅ `flake8` - Python コードの静的解析

**使い方:**

```powershell
# 自動実行: コミット時に自動でチェック・修正が走る
git add .
git commit -m "Add new scene"  # pre-commitが自動実行される

# 手動実行: 全ファイルに対してチェック
pre-commit run --all-files

# 特定のフックをスキップしてコミット（非推奨）
git commit -m "Commit message" --no-verify
```

**初回実行時の注意:**
- 初回は各フックのツールをダウンロードするため、時間がかかります
- 2回目以降は高速に動作します

**カスタマイズ:**
- `.pre-commit-config.yaml` でフックの設定を変更可能
- `.markdownlint.json` で Markdown のルールをカスタマイズ可能

## 📖 ワークフロー

### 1. ストーリー作成

```powershell
# story/ 配下で設定ファイルを編集
code story/00_outline.md
code story/02_plot.md
code story/03_characters.yaml
```

### 2. シーン設計

```powershell
# scenes/ に新しいシーンを作成
code scenes/01-002_conflict.md
```

各シーンファイルには以下を記述:
- YAMLフロントマター（メタ情報）
- コマ割り指示
- 台詞・モノローグ
- 演出・技術メモ

### 3. ポーズ・背景準備

```powershell
# Blenderでポーズ作成
blender art/poses/character_running.blend

# レンダリング出力 → art/renders/
```

### 4. ネーム→本作画

```powershell
# Kritaで作業
krita art/krita/episode01_page01.kra
```

### 5. ドキュメント生成

```powershell
# HTML版ビルド
make html

# PDF版ビルド（LaTeX）
make pdf

# LaTeX原稿ビルド
make tex
```

## 🛠️ Makefile コマンド

```powershell
make all       # HTML + PDF を一括ビルド
make html      # HTML ドキュメント生成
make pdf       # PDF ドキュメント生成 (Quarto)
make tex       # LaTeX 原稿ビルド (jlreq)
make pages     # 漫画ページレンダリング（カスタムスクリプト）
make preview   # Quarto プレビューサーバー起動
make clean     # ビルド成果物削除
```

## 📐 シーンファイル例

`scenes/01-001_opening.md`:

```markdown
---
scene_id: "01-001"
episode: 1
scene_number: 1
title: "出会いの朝"
location: "学校の教室"
characters: ["田中太郎", "転校生"]
estimated_pages: 4
---

# シーン 01-001: 出会いの朝

## ページ 1

### コマ1 (大ゴマ)
**構図**: 通学路を走る太郎の全身
**セリフ**: 太郎「やべっ、遅刻する〜！」
**描写指示**: 桜の花びらが舞っている
**参考資料**: `art/poses/running_fullbody_01.blend`
```

## 🎯 数式サポート

Quarto/LaTeX で数式を記述可能:

```markdown
速度の計算:
$$v = \frac{dx}{dt}$$
```

## 🤝 コントリビューション

1. Fork this repository
2. Create a feature branch: `git checkout -b feature/new-scene`
3. Commit changes: `git commit -am 'Add new scene'`
4. Push to branch: `git push origin feature/new-scene`
5. Submit a Pull Request

## 📜 ライセンス

MIT License - 詳細は [LICENSE](LICENSE) を参照

## 🌐 GitHub Pages デプロイ

### 自動デプロイの仕組み

`main` ブランチへの push で自動的に GitHub Pages にデプロイされます:

1. GitHub Actions が Quarto ドキュメントをビルド
2. `_site/` ディレクトリの内容を `gh-pages` ブランチに push
3. GitHub Pages が自動的に公開

### 初回セットアップ（リポジトリ管理者のみ）

GitHub リポジトリの設定で GitHub Pages を有効化する必要があります:

1. リポジトリの **Settings** → **Pages** に移動
2. **Source** を「Deploy from a branch」に設定
3. **Branch** で `gh-pages` / `/ (root)` を選択
4. **Save** をクリック

数分後、以下のURLで公開されます:
```
https://[username].github.io/manga-production/
```

### 注意事項

⚠️ **重要な注意点:**

1. **プライベートリポジトリの場合**
   - GitHub Free プランでは GitHub Pages は公開されません
   - GitHub Pro 以上のプランが必要です
   - または、リポジトリを Public にする必要があります

2. **LFS ファイルの扱い**
   - GitHub Pages では Git LFS ファイルは展開されません
   - 画像・動画などの大容量ファイルは Actions 内で処理されます
   - 公開サイトには処理済みの HTML のみが含まれます

3. **ビルド時間**
   - LaTeX パッケージのインストールに時間がかかります（初回 5-10分）
   - 2回目以降はキャッシュにより高速化されます

4. **デプロイの確認**
   - GitHub Actions タブで進行状況を確認できます
   - エラーが発生した場合はログを確認してください

### ローカルプレビュー

公開前にローカルで確認:

```powershell
# Quarto プレビューサーバー起動
quarto preview

# ブラウザで http://localhost:4200 を開く
```

### カスタムドメインの設定（オプション）

独自ドメインを使用する場合:

1. リポジトリルートに `CNAME` ファイルを作成:
   ```
   your-domain.com
   ```

2. DNS レコードを設定:
   ```
   CNAME  your-domain.com  [username].github.io
   ```

3. GitHub Settings → Pages → Custom domain で設定

## 🔗 参考リンク

- [Quarto Documentation](https://quarto.org/)
- [GitHub Pages Documentation](https://docs.github.com/pages)
- [Blender Manual](https://docs.blender.org/)
- [Krita Manual](https://docs.krita.org/)
- [ControlNet Paper](https://arxiv.org/abs/2302.05543)
- [LaTeX jlreq Class](https://www.ctan.org/pkg/jlreq)

---

**作成日**: 2025-10-15  
**著者**: [著者名]
