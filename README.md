
# Hotel Booking Site - Deployment

## 專案介紹

本專案為使用 Flask 與 PostgreSQL 開發的旅館訂房網站，
並使用 HTML、CSS 及 Bootstrap 進行網頁美化與響應式設計。

本次實作延續 Practice 3 的訂房系統，
加入環境變數設定及雲端資料庫連線功能，
並使用 GitHub 與 Render 進行網站部署。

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
- 使用環境變數保護資料庫密碼及金鑰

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

若尚未建立資料庫，請先建立 my_hotel，
並執行 database.sql 初始化資料表及房間資料。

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
3. 使用 pgAdmin 連接雲端資料庫。
4. 執行 database.sql 初始化資料表及房間資料。
5. 在 Render 建立 Web Service 並連接 GitHub Repository。
6. 設定 Build Command 及 Start Command。
7. 設定雲端環境變數。
8. 完成部署並測試網站功能。

### Build Command

```bash
pip install -r requirements.txt
```

### Start Command

```bash
gunicorn app:app
```

### Environment Variables

- DATABASE_URL：Render PostgreSQL 資料庫連線網址
- SECRET_KEY：Flask 隨機金鑰

## 測試結果

- 本機網站啟動：成功。
- 本機資料庫連線：成功。
- 首頁及 CSS 樣式：正常顯示。
- 雲端資料庫連線：待測試。
- Render 網站部署：待完成。
- 線上訂房功能：待測試。

## 專案連結

GitHub Repository：

https://github.com/Rita-0215/hotel-booking-deployment

Render Website：

待部署完成後更新。
