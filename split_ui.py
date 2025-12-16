import tkinter as tk

from pypdf import PdfWriter

import utils


class PDFSplitUI:
    def __init__(self, parent):
        self.frame = tk.Frame(parent)
        self.frame.pack(fill="both", expand=True)

        # PDFファイル選択エリア
        tk.Label(
            self.frame, text="PDFファイルを選択してください:", font=("Meiryo UI", 12)
        ).pack(pady=5)
        self.file_path = tk.StringVar()
        tk.Entry(
            self.frame, textvariable=self.file_path, state="readonly", width=50
        ).pack(pady=5)
        tk.Button(
            self.frame,
            text="PDFを選択",
            font=("Meiryo UI", 10),
            command=self.select_file,
        ).pack(pady=5)

        # ページ範囲選択エリア
        allowed_chars = ("0-9", ",", "-")  # 入力可能な文字を限定
        validate_cmd = utils.create_validation_command(parent, allowed_chars)
        tk.Label(
            self.frame,
            text="ページ範囲をカンマ区切りで指定してください:\n例:1-3,5",
            font=("Meiryo UI", 12),
        ).pack(pady=5)
        self.page_range = tk.StringVar()
        tk.Entry(
            self.frame,
            textvariable=self.page_range,
            validate="key",
            validatecommand=(validate_cmd, "%S"),
            width=40,
        ).pack(pady=5)

        # 分割実行ボタン
        tk.Button(
            self.frame,
            text="分割を実行",
            font=("Meiryo UI", 10, "bold"),
            bg="salmon1",
            command=self.split_pdf,
        ).pack(pady=10)

    def select_file(self):
        """PDFファイルを選択"""
        file = utils.select_pdf_file()
        if file:
            self.file_path.set(file)

    def split_pdf(self):
        """PDFを指定範囲で分割"""
        input_file = self.file_path.get()
        input_file_name = utils.extract_file_name(input_file, extension=False)
        ranges = self.page_range.get()

        if not input_file:
            utils.show_warning_message("PDFファイルを選択してください。")
            return

        reader = utils.validate_pdf_file(input_file)
        if reader is None:
            return

        if not utils.validate_page_ranges(ranges, total_pages=len(reader.pages)):
            return

        try:
            save_dir = utils.select_save_location(is_directory=True)
            if not save_dir:
                return

            page_ranges = self.parse_ranges(ranges)

            for idx, page_range in enumerate(page_ranges):
                writer = PdfWriter()
                for page_num in range(page_range[0] - 1, page_range[1]):
                    writer.add_page(reader.pages[page_num])

                output_file = f"{save_dir}/{input_file_name}_part_{idx + 1}.pdf"
                with open(output_file, "wb") as f:
                    writer.write(f)

            utils.show_info_message(
                f"PDFを{len(page_ranges)}ファイルに分割しました。\n保存先: {save_dir}"
            )

        except Exception as e:
            utils.show_error_message(f"分割処理中にエラーが発生しました:{e}")

    def parse_ranges(self, ranges):
        parsed_ranges = []
        try:
            for part in ranges.split(","):
                if "-" in part:
                    start, end = map(int, part.split("-"))
                    parsed_ranges.append((start, end))
                else:
                    page = int(part)
                    parsed_ranges.append((page, page))
            return parsed_ranges
        except ValueError:
            raise ValueError("ページ範囲が無効です。")
