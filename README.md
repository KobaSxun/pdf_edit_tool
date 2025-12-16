# PDF編集ツール
PDFの編集ができます。
ローカル環境で動作します。

<img width="386" height="274" alt="Image" src="https://github.com/user-attachments/assets/af5de2cd-e15c-42cf-9925-d302bfc19c65" />

## 動作環境
- Python 3.10以上推奨
- 必要なライブラリは `requirements.txt` に記載

## 主な機能
### PDF 結合
- 複数のPDFを指定順で1つのPDFに結合

### PDF 分割
- 指定したページ範囲でPDFを分割
- 指定例
  - `1-3,5,7-9`

### PDF 回転
- PDF全ページを一括回転
- 対応角度
  - 90°
  - 180°
  - 270°

## 注意事項
- 暗号化されたPDFは処理できません
- PDF以外のファイルは処理できません
- 大容量のPDFファイルでは処理に時間がかかる場合があります
