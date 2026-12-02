# file-translators

以 Jupyter Notebook 試作的檔案文字翻譯工具，目前主要用於翻譯類似 INI 的遊戲本地化文字，目標語言為繁體中文。

## 專案內容

| 檔案 | 說明 | 狀態 |
| --- | --- | --- |
| `ini_translator.ipynb` | 使用 `googletrans` 翻譯引號中的文字，並將結果寫入 `.cht` 檔案。 | 試作中 |
| `json_translator.ipynb` | 遞迴翻譯 JSON 字串值，保留 key、資料結構與非字串值。 | 試作中 |

目前的 INI Notebook 範例是針對遊戲本地化檔案設計，並非通用的 INI 解析器。Notebook 中的來源路徑、輸出路徑及檔案編碼設定，可能需要依你的檔案結構修改。

## 環境需求

- Python
- Jupyter Notebook
- `googletrans`

## 安裝與執行

在專案目錄中建立並啟用虛擬環境，然後安裝依賴：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install jupyter googletrans
```

啟動 Jupyter Notebook：

```powershell
jupyter notebook
```

在瀏覽器中開啟 `ini_translator.ipynb`，依序執行儲存格。開始批次翻譯前，請先檢查 Notebook 中的 `path`，確認來源 `.int` 檔案存在，並建立所需的輸出目錄。範例讀取 UTF-16 LE 編碼的檔案，並以相同編碼寫出翻譯結果。

翻譯 JSON 時，開啟 `json_translator.ipynb`，設定 `resource_pack_root` 為資源包根目錄後依序執行儲存格。範例預設將 `assets/abundant_atmosphere/lang/zh_cn.json` 從簡體中文（`zh-cn`）翻譯成繁體中文（`zh-tw`），並另存為 `zh_tw.json`，不會覆寫來源檔案。

## 注意事項

- `googletrans` 需要網路連線，翻譯文字會傳送至第三方翻譯服務；請勿用於不應外傳的內容。
- 機器翻譯可能不準確，請在使用前檢查翻譯結果及檔案格式。
- 本專案仍在試作階段，尚未提供通用格式解析或錯誤復原。
