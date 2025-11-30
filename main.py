import argparse
import sys
from pathlib import Path

from pypdf import PdfWriter


def merge_pdfs(pdf_files: list[str], output_path: str) -> None:
    """複数のPDFファイルを1つに結合する"""
    writer = PdfWriter()

    for pdf_file in pdf_files:
        path = Path(pdf_file)
        if not path.exists():
            print(f"エラー: ファイルが見つかりません: {pdf_file}", file=sys.stderr)
            sys.exit(1)
        if not path.suffix.lower() == ".pdf":
            print(f"警告: PDFファイルではない可能性があります: {pdf_file}", file=sys.stderr)

        writer.append(pdf_file)

    with open(output_path, "wb") as f:
        writer.write(f)

    print(f"結合完了: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="複数のPDFファイルを1つに結合する")
    parser.add_argument("input_files", nargs="+", help="結合するPDFファイル（順序通りに結合）")
    parser.add_argument("-o", "--output", default="merged.pdf", help="出力ファイル名（デフォルト: merged.pdf）")

    args = parser.parse_args()

    merge_pdfs(args.input_files, args.output)


if __name__ == "__main__":
    main()
