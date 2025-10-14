# Makefile for Manga Production Pipeline
# 漫画制作自動化ビルドシステム

.PHONY: all clean pages pdf html preview help

# デフォルトターゲット
all: html pdf

# ヘルプ
help:
	@echo "Manga Production Build System"
	@echo "=============================="
	@echo ""
	@echo "Available targets:"
	@echo "  make all       - Build HTML and PDF documentation"
	@echo "  make html      - Build HTML documentation"
	@echo "  make pdf       - Build PDF documentation"
	@echo "  make pages     - Render manga pages from scenes"
	@echo "  make preview   - Start Quarto preview server"
	@echo "  make clean     - Clean build artifacts"
	@echo "  make tex       - Build LaTeX manuscript"
	@echo ""

# Quartoドキュメントのビルド
html:
	@echo "Building HTML documentation..."
	quarto render --to html

pdf:
	@echo "Building PDF documentation..."
	quarto render --to pdf

# Quartoプレビューサーバー起動
preview:
	@echo "Starting Quarto preview server..."
	quarto preview

# LaTeX原稿のビルド
tex:
	@echo "Building LaTeX manuscript..."
	cd src && lualatex -interaction=nonstopmode -synctex=1 manuscript.tex
	cd src && lualatex -interaction=nonstopmode -synctex=1 manuscript.tex
	@echo "PDF created: src/manuscript.pdf"

# 漫画ページのレンダリング（カスタムスクリプト経由）
pages:
	@echo "Rendering manga pages from scenes..."
	@if exist scripts\render_pages.py ( \
		python scripts\render_pages.py \
	) else ( \
		echo "Warning: scripts/render_pages.py not found. Skipping page rendering." \
	)

# クリーンアップ
clean:
	@echo "Cleaning build artifacts..."
	-rmdir /s /q build
	-del /q src\*.aux src\*.log src\*.out src\*.synctex.gz src\*.toc
	-rmdir /s /q .quarto
	@echo "Clean complete."

# ビルドディレクトリ作成
build:
	@if not exist build mkdir build
