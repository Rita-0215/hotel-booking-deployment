# Hotel Booking Site - Deployment

## 專案介紹

本專案為使用 Flask 與 PostgreSQL 開發的旅館訂房網站，並使用 HTML、CSS 及 Bootstrap 進行網頁美化與響應式設計。

本次實作延續 Practice 3 的訂房系統，加入環境變數設定及雲端資料庫連線功能，並使用 GitHub 與 Render 完成網站部署，使使用者能夠透過公開網址瀏覽網站及進行線上訂房。

## 系統功能

- 旅店首頁及線上訂房頁面
- 從資料庫讀取房型資訊
- 入住及退房日期驗證
- 顯示錯誤日期提示訊息
- 自動計算住宿費用
- 儲存旅客及訂房資料
- 首頁動態顯示訂房紀錄及統計資訊
- Bootstrap 響應式網頁設計
- 支援本機及雲端 PostgreSQL 資料庫
- 使用環境變數管理資料庫密碼及金鑰

## 使用技術

- Python
- Flask
- Flask-WTF
- Flask-SQLAlchemy
- PostgreSQL
- HTML
- CSS
- Bootstrap 5
- python-dotenv
- Gunicorn
- GitHub
- Render

## 專案檔案架構

```
hotel-booking-deployment/
├── static/
│   └── style.css
├── templates/
│   ├── index.html
│   └── booking.html
├── app.py
├── database.sql
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

- app.py：Flask 網站主程式及資料庫連線設定。
- index.html：旅店首頁及訂房紀錄顯示。
- booking.html：線上訂房表單。
- style.css：網站版面及樣式設計。
- database.sql：資料表建立及初始房間資料。
- requirements.txt：專案所需的 Python 套件。
- .env.example：環境變數設定範例。
- .gitignore：避免將機密資訊及虛擬環境上傳至 GitHub。
- README.md：專案介紹及執行、部署說明。

## 本機執行方式

### 1. 建立並啟用虛擬環境

```powershell
python -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 2. 安裝所需套件

```powershell
python -m pip install -r requirements.txt
```

### 3. 設定 PostgreSQL 資料庫

- 資料庫名稱：my_hotel
- 使用者名稱：postgres
- 主機位置：127.0.0.1
- 連接埠：5432

資料庫包含以下三張資料表：

- room：房間資料
- guest：旅客資料
- booking：訂房紀錄

若尚未建立資料庫，請先建立 my_hotel，並執行 database.sql 初始化資料表及房間資料。

### 4. 設定環境變數

參考 .env.example 建立 .env 檔案。

```dotenv
PGPASSWORD=your_postgresql_password
SECRET_KEY=your_secret_key
PORT=5005
```

請自行填入 PostgreSQL 密碼及隨機產生的金鑰。

.env 包含機密資訊，不應上傳至 GitHub。

### 5. 啟動網站

```powershell
python app.py
```

開啟瀏覽器並前往：

http://127.0.0.1:5005

## Render 雲端部署方式

1. 將專案程式碼上傳至 GitHub。
2. 在 Render 建立 PostgreSQL 資料庫。
3. 使用 pgAdmin 連接雲端資料庫，並設定 SSL 連線。
4. 執行 database.sql 初始化資料表及房間資料。
5. 在 Render 建立 Web Service 並連接 GitHub Repository。
6. 設定執行環境、Build Command 及 Start Command。
7. 設定雲端環境變數。
8. 執行部署，確認 Web Service 狀態為 Live。
9. 開啟公開網站並測試線上訂房功能。
10. 使用 pgAdmin 確認訂房資料成功儲存至雲端資料庫。

### Web Service 設定

| 項目 | 設定 |
|---|---|
| Name | hotel-booking-deployment |
| Language | Python 3 |
| Branch | main |
| Region | Oregon (US West) |
| Root Directory | 留空 |
| Compute | Free |

### Build Command

```bash
pip install -r requirements.txt
```

### Start Command

```bash
gunicorn app:app
```

### Environment Variables

- DATABASE_URL：Render PostgreSQL 的 Internal Database URL。
- SECRET_KEY：Flask 隨機金鑰。

環境變數直接設定於 Render 平台，不將實際資料庫密碼及金鑰寫入程式碼或上傳至 GitHub。

## 測試結果

| 測試項目 | 測試結果 |
|---|---|
| 本機網站啟動 | 成功 |
| 本機資料庫連線 | 成功 |
| 首頁及 CSS 樣式 | 正常顯示 |
| pgAdmin 連接雲端資料庫 | 成功 |
| 雲端資料表及初始房間資料建立 | 成功 |
| Render 網站部署 | 成功（Live） |
| 公開網站存取 | 成功 |
| 線上訂房功能 | 成功 |
| 住宿費用計算 | 正確 |
| 首頁訂房紀錄更新 | 成功 |
| 雲端資料庫寫入 | 成功 |

### 線上訂房測試紀錄

| 項目 | 測試資料 |
|---|---|
| 訂房編號 | 1 |
| 房號 | 101 |
| 房型 | Single Room |
| 入住日期 | 2026-12-24 |
| 退房日期 | 2026-12-26 |
| 住宿天數 | 2 晚 |
| 每晚費用 | NT$1,000 |
| 住宿總費用 | NT$2,000 |

完成線上訂房後，首頁成功顯示新增的訂房紀錄，並透過 pgAdmin 執行以下 SQL 指令進行驗證：

```sql
SELECT * FROM booking;
```

查詢結果與網站顯示的訂房資料一致，確認 Flask 網站與 Render PostgreSQL 資料庫能夠正常連線及進行資料讀寫。

## 注意事項

- 本專案使用 Render 免費方案，網站閒置後可能進入休眠狀態，再次開啟時需要等待服務重新啟動。
- 本機執行使用 Flask，雲端部署使用 Gunicorn。
- 本網站為課程實作用途，尚未實作完整的使用者身分驗證及房間重複預訂防護，請使用測試資料進行操作。

## 專案連結

GitHub Repository：

https://github.com/Rita-0215/hotel-booking-deployment

Render Website：

https://hotel-booking-deployment.onrender.com
