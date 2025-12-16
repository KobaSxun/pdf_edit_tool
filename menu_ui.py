import tkinter as tk

from merge_ui import PDFMergeUI
from rotate_ui import PDFRotateUI
from split_ui import PDFSplitUI
from utils import load_and_resize_image, resource_path


class PDFToolApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF 編集ツール")
        self.root.geometry("720x480+300+200")
        self.root.resizable(False, False)
        self.root.iconbitmap(resource_path("images/icon.ico"))

        self.icon_back = load_and_resize_image(resource_path("images/back.png"), 30, 30)
        self.icon_close = load_and_resize_image(
            resource_path("images/close.png"), 30, 30
        )

        # ヘッダー
        self.header_frame = tk.Frame(root)
        self.header_frame.pack(side="top", fill="x", pady=5)

        self.back_button = tk.Button(
            self.header_frame,
            image=self.icon_back,
            compound="top",
            state="disabled",
            command=self.show_main_menu,
        )
        self.back_button.pack(side="left", padx=20)

        self.exit_button = tk.Button(
            self.header_frame, image=self.icon_close, compound="top", command=root.quit
        )
        self.exit_button.pack(side="right", padx=20)

        self.title_label = tk.Label(
            self.header_frame,
            text="PDF 編集ツール",
            font=("Meiryo UI", 20, "bold"),
            anchor="center",
        )
        self.title_label.pack(pady=10)

        # メインフレーム
        self.main_frame = tk.Frame(root)
        self.main_frame.pack(fill="both", expand=True)

        # 初期表示
        self.show_main_menu()

    def clear_frame(self):
        """メインフレームをクリア"""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def control_back_button(self, is_main_menu):
        """戻るボタンの有効・無効の制御"""
        if is_main_menu == True:
            self.back_button.config(state="disabled")
        else:
            self.back_button.config(state="normal")

    def show_main_menu(self):
        """メインメニュー画面を表示"""
        self.clear_frame()
        self.title_label.config(text="PDF 編集ツール")
        self.control_back_button(True)

        # メインフレーム全体を中央寄せ
        self.main_frame.grid_rowconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(4, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_columnconfigure(4, weight=1)

        # ボタンサイズ
        button_width = 150
        button_height = 150
        # 画像リサイズ
        self.icon_merge = load_and_resize_image(resource_path("images/merge.png"))
        self.icon_split = load_and_resize_image(resource_path("images/split.png"))
        self.icon_rotate = load_and_resize_image(resource_path("images/rotate.png"))

        # 各機能のボタンを`grid`で配置
        self.merge_button = tk.Button(
            self.main_frame,
            text="結合",
            font=("Meiryo UI", 20, "bold"),
            image=self.icon_merge,
            compound="bottom",
            command=lambda: self.open_function_screen(PDFMergeUI, "PDF 結合ツール"),
            width=button_width,
            height=button_height,
        )
        self.merge_button.grid(row=2, column=1, padx=10, pady=10)

        self.split_button = tk.Button(
            self.main_frame,
            text="分割",
            font=("Meiryo UI", 20, "bold"),
            image=self.icon_split,
            compound="bottom",
            command=lambda: self.open_function_screen(PDFSplitUI, "PDF 分割ツール"),
            width=button_width,
            height=button_height,
        )
        self.split_button.grid(row=2, column=2, padx=10, pady=10)

        self.rotate_button = tk.Button(
            self.main_frame,
            text="回転",
            font=("Meiryo UI", 20, "bold"),
            image=self.icon_rotate,
            compound="bottom",
            command=lambda: self.open_function_screen(PDFRotateUI, "PDF 回転ツール"),
            width=button_width,
            height=button_height,
        )
        self.rotate_button.grid(row=2, column=3, padx=10, pady=10)

    def open_function_screen(self, ui_class, title_text):
        """各機能画面に遷移する際の処理"""
        self.clear_frame()
        ui_class(self.main_frame)
        self.title_label.config(text=title_text)
        self.control_back_button(False)
