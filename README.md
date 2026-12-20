# ER 圖速寫

用文字描述資料表，即時畫出資料庫關聯圖（ER 圖）的網頁工具。整個編輯器是單一靜態檔 `public/index.html`，所有運算都在瀏覽器內完成，不需要後端。

## 功能

- 左邊用簡單語法輸入資料表、欄位與關聯，右邊即時畫出可拖曳的資料表與鴉爪符號連線
- 自動排列、縮放平移、復原／重做
- 匯出 PostgreSQL、MySQL、SQL Server、SQLite 建表 SQL
- 匯出 PNG／JPG／SVG 圖片，下載或開啟專案檔（.json）
- 內容自動保存在瀏覽器的 localStorage

## 語法範例

```
Customer
-
CustomerID PK integer IDENTITY
Name varchar(100)
Email varchar(200) UNIQUE

Order as o
-
OrderID PK integer IDENTITY
CustomerID integer FK >- Customer.CustomerID
```

關聯符號：`>-` 多對一、`-<` 一對多、`-` 一對一、`>-<` 多對多，加 `0` 表示可選（例如 `>-0`）。

## 本機執行

需要 Python 3.8 以上，只用標準函式庫，不需安裝任何套件。

```bash
python3 scripts/serve.py                         # 預設 http://0.0.0.0:18437/
PORT=8080 HOST=127.0.0.1 python3 scripts/serve.py
```

也可以直接用瀏覽器開啟 `public/index.html`。

## 以 systemd 常駐服務

```bash
cp deploy/er-sketch.service ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now er-sketch.service
```

服務檔中的路徑與連接埠請依實際環境調整。

## 注意事項

- 字型從 Google Fonts 載入；離線時會改用系統字型，功能不受影響。
- 瀏覽器只在安全環境（HTTPS 或 `localhost`）開放剪貼簿 API。以區域網路 `http://` 存取時，文字複製會改用相容做法，「複製圖片」則無法使用，請改用下載或「預覽並另存」。
