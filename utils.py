import os
import re
import sys
from tkinter import filedialog, messagebox
from tkinter.simpledialog import askstring

from PIL import Image, ImageTk
from pypdf import PdfReader


def select_pdf_file():
    """ファイル選択ダイアログを表示し、選択されたファイルパスを返す"""
    file_path = filedialog.askopenfilename(
        title="PDFファイルを選択してください",
        filetypes=[("PDFファイル", "*.pdf")],
    )
    return file_path


def select_multiple_pdf_files():
    """複数選択可のダイアログを表示し、選択されたファイルパスのリストを返す"""
    file_paths = filedialog.askopenfilenames(
        title="複数のPDFファイルを選択してください",
        filetypes=[("PDFファイル", "*.pdf")],
    )
    return file_paths


def select_save_location(default_extension=".pdf", is_directory=False):
    """保存先を選択するダイアログを表示し、選択されたファイルパスを返す"""
    if is_directory == True:
        save_path = filedialog.askdirectory(title="保存先のフォルダを選択してください")
    else:
        save_path = filedialog.asksaveasfilename(
            title="保存先を選択してください",
            defaultextension=default_extension,
            filetypes=[("PDFファイル", "*.pdf")],
        )
    return save_path


def show_info_message(message):
    """成功メッセージを表示"""
    messagebox.showinfo("成功", message)


def show_warning_message(message):
    """警告メッセージを表示"""
    messagebox.showwarning("警告", message)


def show_error_message(message):
    """エラーメッセージを表示"""
    messagebox.showerror("エラー", message)


def validate_pdf_file(file_path):
    """PDFファイルの存在と有効性の検証・複合"""
    file_name = extract_file_name(file_path)

    if not file_path or not file_path.lower().endswith(".pdf"):
        show_error_message("PDFファイルを選択してください。")
        return None
    if not os.path.exists(file_path):
        show_error_message(f"{file_path}が存在しません。")
        return None
    try:
        reader = PdfReader(file_path)

        if reader.is_encrypted:
            return decrypt_file(file_name, reader)

        return reader

    except Exception as e:
        show_error_message(f"{file_name}は無効なPDFファイルです:{e}")
        return None


def decrypt_file(file_name, reader):
    """PDFファイルの複合"""

    while True:
        password = askstring(
            "パスワード入力",
            f"{file_name}が暗号化されています\n続行するにはパスワードを入力してください:",
        )
        if password is None:
            return None

        if not password:
            show_warning_message("パスワードが入力されていません")
            continue

        if reader.decrypt(password):
            return reader

        show_warning_message("パスワードが正しくありません")


def validate_page_ranges(page_ranges, total_pages):
    """ページ範囲の有効性確認"""
    try:
        for r in page_ranges.split(","):
            if "-" in r:
                start, end = map(int, r.split("-"))
                if start < 1 or end > total_pages or start > end:
                    raise ValueError
            else:
                page = int(r)
                if page < 1 or page > total_pages:
                    raise ValueError
        return True
    except ValueError:
        show_warning_message(
            "指定されたページ範囲が無効です\nページ範囲を確認してください"
        )
        return False


def resource_path(image_path):
    """PyInstaller でバンドルされたリソースへのパスを取得"""
    if hasattr(sys, "_MEIPASS"):
        # PyInstaller の一時ディレクトリ
        return os.path.join(sys._MEIPASS, image_path)
    return os.path.join(os.path.abspath("."), image_path)


def load_and_resize_image(image_path, width=100, height=100):
    """画像の読込・リサイズ"""
    image = Image.open(image_path)
    resized_image = image.resize((width, height), Image.LANCZOS)
    return ImageTk.PhotoImage(resized_image)


def extract_file_name(file_path, extension=True):
    """ファイルパスからファイル名を抽出"""
    if extension:
        return os.path.basename(file_path)
    else:
        return os.path.splitext(os.path.basename(file_path))[0]


def create_validation_command(parent, allowed_chars):
    """許可された文字のみ入力可能にするバリデーションコマンドを作成"""
    pattern = r"^[" + "".join(allowed_chars) + r"]*$"

    def validate_input(char):
        return re.match(pattern, char) is not None

    return parent.register(validate_input)
