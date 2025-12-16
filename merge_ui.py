import tkinter as tk

from pypdf import PdfWriter

import utils


class PDFMergeUI:
    def __init__(self, parent):
        self.top_frame = tk.Frame(parent)
        self.main_frame = tk.Frame(parent, padx=10, pady=10)
        self.bottom_frame = tk.Frame(parent, pady=10)

        self.top_frame.pack(fill="x")
        self.main_frame.pack(fill="both", expand=True)
        self.bottom_frame.pack(fill="x")

        self.left_frame = tk.Frame(self.main_frame)
        self.right_frame = tk.Frame(self.main_frame, padx=10)

        self.left_frame.pack(side="left", fill="both", expand=True)
        self.right_frame.pack(side="right", fill="y")

        tk.Label(
            self.top_frame,
            text="結合するPDFファイルを追加してください:\n※上から順に結合されます",
            font=("Meiryo UI", 12),
        ).pack(pady=5)

        self.file_listbox = tk.Listbox(
            self.left_frame, selectmode="multiple", width=50, height=15
        )
        self.file_listbox.pack(fill="both", expand=True, padx=10, pady=5)

        button_width = 15
        button_height = 2

        tk.Button(
            self.right_frame,
            text="PDFを追加",
            font=("Meiryo UI", 10),
            command=self.add_file,
            width=button_width,
            height=button_height,
        ).pack(pady=5)

        tk.Button(
            self.right_frame,
            text="PDFを削除",
            font=("Meiryo UI", 10),
            command=self.remove_selected_file,
            width=button_width,
            height=button_height,
        ).pack(pady=5)

        tk.Button(
            self.right_frame,
            text="↑",
            font=("Meiryo UI", 10),
            command=self.move_up,
            width=button_width,
            height=button_height,
        ).pack(pady=5)

        tk.Button(
            self.right_frame,
            text="↓",
            font=("Meiryo UI", 10),
            command=self.move_down,
            width=button_width,
            height=button_height,
        ).pack(pady=5)

        tk.Button(
            self.bottom_frame,
            text="結合を実行",
            font=("Meiryo UI", 10, "bold"),
            bg="salmon1",
            command=self.merge_pdfs,
        ).pack(pady=10)

    def add_file(self):
        """PDFを追加"""
        file_paths = utils.select_multiple_pdf_files()
        if file_paths:
            for file_path in file_paths:
                self.file_listbox.insert(tk.END, file_path)

    def remove_selected_file(self):
        """選択されたファイルを削除"""
        selected_items = self.file_listbox.curselection()
        for index in reversed(selected_items):
            self.file_listbox.delete(index)

    def move_up(self):
        """選択されたファイルを上に移動"""
        selected_items = self.file_listbox.curselection()
        for index in selected_items:
            if index > 0:
                file = self.file_listbox.get(index)
                self.file_listbox.delete(index)
                self.file_listbox.insert(index - 1, file)
                self.file_listbox.select_set(index - 1)

    def move_down(self):
        """選択されたファイルを下に移動"""
        selected_items = self.file_listbox.curselection()
        for index in reversed(selected_items):
            if index < self.file_listbox.size() - 1:
                file = self.file_listbox.get(index)
                self.file_listbox.delete(index)
                self.file_listbox.insert(index + 1, file)
                self.file_listbox.select_set(index + 1)

    def merge_pdfs(self):
        """PDFを結合"""
        file_list = self.file_listbox.get(0, tk.END)

        if not file_list:
            utils.show_warning_message("結合するPDFを追加してください。")
            return

        save_path = utils.select_save_location()
        if not save_path:
            return

        try:
            writer = PdfWriter()
            for file in file_list:
                reader = utils.validate_pdf_file(file)
                if reader is None:
                    return
                for page in reader.pages:
                    writer.add_page(page)

            with open(save_path, "wb") as merged_file:
                writer.write(merged_file)
        except Exception as e:
            utils.show_error_message(f"結合処理中にエラーが発生しました:\n{e}")
            return

        utils.show_info_message(
            f"{len(file_list)} 個のPDFを結合しました。\n保存先: {save_path}"
        )
