# file-translators

以 Jupyter Notebook 執行的檔案文字翻譯工具，可一次讀取並翻譯多個本地化檔案，目標語言為繁體中文。

## 專案內容

| 檔案 | 說明 | 狀態 |
| --- | --- | --- |
| `exe.ipynb` | 專案執行入口，可一次讀取並翻譯多個檔案。 | 使用入口 |
| `ini_translator.ipynb` | 使用 `googletrans` 翻譯引號中的文字，並將結果寫入 `.cht` 檔案。 | 試作中 |
| `json_translator.ipynb` | 遞迴翻譯 JSON 字串值，保留 key、資料結構與非字串值。 | 試作中 |

目前的 INI Notebook 範例是針對遊戲本地化檔案設計，並非通用的 INI 解析器。Notebook 中的來源路徑、輸出路徑及檔案編碼設定，可能需要依你的檔案結構修改。

## 環境需求

- Python (測試版本為3.14.3)
- [googletrans](https://pypi.org/project/googletrans/)
- [OpenCC](https://pypi.org/project/OpenCC/)


## 注意事項

- `googletrans` 需要網路連線，翻譯文字會傳送至第三方翻譯服務；請勿用於不應外傳的內容。

