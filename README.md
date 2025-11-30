# integration-pdf

複数のPDFファイルを1つに結合するコマンドラインツール

## インストール

```bash
uv sync
```

## 使い方

```bash
uv run python main.py [オプション] <入力PDF1> <入力PDF2> ...
```

### オプション

| オプション | 説明 |
|------------|------|
| `-o`, `--output` | 出力ファイル名（デフォルト: `merged.pdf`） |

### 例

```bash
# 3つのPDFを結合（デフォルトでmerged.pdfに出力）
uv run python main.py file1.pdf file2.pdf file3.pdf

# 出力ファイル名を指定
uv run python main.py -o output.pdf file1.pdf file2.pdf file3.pdf

# カレントディレクトリの全PDFを結合
uv run python main.py -o combined.pdf *.pdf
```

引数で渡した順序でPDFが結合されます。
