# 比特幣即時價格追蹤器 💰

一個簡單易用的 Python 程式，可以即時抓取並顯示比特幣價格。

## 功能特色 ✨

- 📊 即時獲取比特幣價格
- 💱 支援多種貨幣顯示（美元、新台幣、歐元）
- 📈 顯示 24 小時價格變化百分比
- 💹 顯示市值資訊
- ⏰ 可自訂更新頻率
- 🎯 單次查詢或持續追蹤模式

## 安裝步驟 🚀

### 1. 確保已安裝 Python 3.6+

```bash
python3 --version
```

### 2. 安裝依賴套件

```bash
pip install -r requirements.txt
```

或直接安裝 requests：

```bash
pip install requests
```

## 使用方法 📖

### 持續追蹤模式（預設每 60 秒更新）

```bash
python bitcoin_tracker.py
```

### 單次查詢模式

```bash
python bitcoin_tracker.py --once
```

或使用簡短選項：

```bash
python bitcoin_tracker.py -o
```

### 自訂更新間隔（例如每 30 秒更新）

```bash
python bitcoin_tracker.py --interval 30
```

或使用簡短選項：

```bash
python bitcoin_tracker.py -i 30
```

### 顯示幫助訊息

```bash
python bitcoin_tracker.py --help
```

## 使用範例 💡

### 範例 1：快速查看當前價格

```bash
python bitcoin_tracker.py -o
```

輸出：
```
🔍 正在獲取比特幣價格...

============================================================
📊 比特幣即時價格 - 2025-10-21 15:34:00
============================================================
💵 美元 (USD): $67,234.50
   📈 24小時變化: +2.45%
💰 新台幣 (TWD): NT$2,145,678.90
   📈 24小時變化: +2.45%
💶 歐元 (EUR): €61,823.45
   📈 24小時變化: +2.45%
📊 市值: $1,324,567,890,123
============================================================
```

### 範例 2：每 10 秒更新一次

```bash
python bitcoin_tracker.py -i 10
```

### 範例 3：使用演示模式（當 API 無法訪問時）

```bash
python bitcoin_tracker.py --demo -o
```

### 範例 4：演示模式持續追蹤（每 10 秒更新）

```bash
python bitcoin_tracker.py -d -i 10
```

### 範例 5：在背景執行

```bash
python bitcoin_tracker.py > bitcoin_log.txt 2>&1 &
```

## 資料來源 📡

本程式支援多個 API 來源，按優先順序嘗試：
1. [Coinbase API](https://docs.cloud.coinbase.com/exchange/reference) - 無需 API 金鑰
2. [Blockchain.info API](https://www.blockchain.com/api) - 無需 API 金鑰
3. [CoinCap API](https://docs.coincap.io/) - 無需 API 金鑰

**演示模式**：當所有 API 都無法訪問時，可以使用 `--demo` 選項來使用模擬數據進行測試和演示。

## 注意事項 ⚠️

1. **網路連線**：需要穩定的網路連線才能獲取即時數據
2. **API 限制**：請勿過於頻繁地查詢（建議間隔至少 10 秒以上）
3. **停止程式**：在持續追蹤模式下，按 `Ctrl+C` 即可停止程式
4. **演示模式**：如果遇到 API 訪問限制或網絡問題，可以使用 `--demo` 選項來體驗程式功能（使用模擬數據）

## 進階使用 🔧

### 將程式設為可執行

在 Linux/Mac 系統上：

```bash
chmod +x bitcoin_tracker.py
./bitcoin_tracker.py
```

### 加入 cron 定時任務

每小時記錄一次比特幣價格：

```bash
0 * * * * /usr/bin/python3 /path/to/bitcoin_tracker.py -o >> /path/to/bitcoin_log.txt
```

## 疑難排解 🔍

### 問題：無法連線到 API

**解決方案**：
- 檢查網路連線
- 確認防火牆設定
- 嘗試使用 VPN

### 問題：顯示編碼錯誤（中文亂碼）

**解決方案**：
```bash
export PYTHONIOENCODING=utf-8
python bitcoin_tracker.py
```

## 授權 📄

MIT License

## 貢獻 🤝

歡迎提交 Issue 或 Pull Request！

## 作者 👨‍💻

由 Claude 協助創建
