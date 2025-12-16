import tkinter as tk

from pypdf import PdfWriter

import utils


class PDFRotateUI:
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

        # 回転角度指定エリア
        self.rotation_angle = tk.IntVar(value=90)
        tk.Label(
            self.frame, text="回転角度を選択してください:", font=("Meiryo UI", 12)
        ).pack(pady=5)

        button_frame = tk.Frame(self.frame)
        button_frame.pack(pady=5)

        self.icon_90_degrees = utils.load_and_resize_image(
            utils.resource_path("images/angle_90.png"), 50, 50
        )
        self.icon_180_degrees = utils.load_and_resize_image(
            utils.resource_path("images/angle_180.png"), 50, 50
        )
        self.icon_270_degrees = utils.load_and_resize_image(
            utils.resource_path("images/angle_270.png"), 50, 50
        )

        tk.Radiobutton(
            button_frame,
            text="90° ",
            font=("Meiryo UI", 12),
            image=self.icon_90_degrees,
            compound="right",
            variable=self.rotation_angle,
            value=90,
        ).pack(side="left", padx=10)

        tk.Radiobutton(
            button_frame,
            text="180° ",
            font=("Meiryo UI", 12),
            image=self.icon_180_degrees,
            compound="right",
            variable=self.rotation_angle,
            value=180,
        ).pack(side="left", padx=10)

        tk.Radiobutton(
            button_frame,
            text="270° ",
            font=("Meiryo UI", 12),
            image=self.icon_270_degrees,
            compound="right",
            variable=self.rotation_angle,
            value=270,
        ).pack(side="left", padx=10)

        # 回転実行ボタン
        tk.Button(
            self.frame,
            text="回転を実行",
            font=("Meiryo UI", 10, "bold"),
            bg="salmon1",
            command=self.rotate_pdf,
        ).pack(pady=10)

    def select_file(self):
        """PDFファイルを選択"""
        file = utils.select_pdf_file()
        if file:
            self.file_path.set(file)

    def rotate_pdf(self):
        """PDFを指定角度で回転"""
        input_file = self.file_path.get()
        angle = self.rotation_angle.get()

        if not input_file:
            utils.show_warning_message("PDFファイルを選択してください。")
            return

        save_path = utils.select_save_location()
        if not save_path:
            return

        try:
            reader = utils.validate_pdf_file(input_file)
            if reader is None:
                return
            writer = PdfWriter()

            for page in reader.pages:
                page.rotate(angle)
                writer.add_page(page)

            with open(save_path, "wb") as output_file:
                writer.write(output_file)

            utils.show_info_message(f"PDFを{angle}°回転しました。\n保存先: {save_path}")

        except Exception as e:
            utils.show_error_message(f"回転処理中にエラーが発生しました:\n{e}")
