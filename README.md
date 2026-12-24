# AZ-802 互動教學平台 · AZ802 Interactive Academy

**版本 v1.4.7** ｜ 繁體中文學習、全英文考試應試 ｜ 單一檔案 WebApp（PWA）

為剛完成 CCNA 網絡基礎、以繁體中文學習但應付全英文 Microsoft AZ-802 考試嘅考生而設嘅 All-in-One 互動學習平台。重疊網絡概念標註「承接 CCNA 已學基礎」，唔重複從零教；重心放喺 AD DS 與混合身份、儲存體與檔案服務、監控排錯／高可用／災難復原。

> 本項目係原創學習工具，**唔係 Microsoft 官方產品**，與 Microsoft 無關。Microsoft、Windows Server、Azure 等商標屬其擁有人。本平台唔保證考試合格；就緒度與預測只作溫習參考。

## 功能

- **自訂考試日期＋動態配速**：倒數、完成百分比、每日配速建議、今日建議模塊、超前／達標／落後狀態燈
- **每日「今日溫乜」任務卡**：30／60／120 分鐘版本、動態調整課程內容、配速唔穩陣時誠實建議加日數或改期（由用家決定）
- **考前工具箱**：三刀流答題心法、Case Study 逆向閱讀、Microsoft Learn 檢索 SOP、NTFS＋SMB 權限速算、RAID 容錯矩陣、排錯反射表
- **溫習資源庫**：分類篩選搜尋，只收官方或可信免費／已購資源，嚴禁 exam dumps 與盜版內容
- **10 大核心模塊**，每模塊五分頁：理論與圖解、影片導航、零跳步 Lab（PowerShell 盲打、Event ID 找茬）、香港跨行業案例、自動批改題庫連信心校準
- **3 套計時模擬考**：Case Study、不可返回 Yes/No 題組、領域得分診斷、弱點傳送門；真實考場介面仿真（flag、回顧清單、Learn 窗格練習）
- **翻卡＋Anki 匯出＋錯題三段式清零**、間隔重溫 1／3／7／14 日、考綱覆蓋地圖、英文題幹拆解、生字即點即收
- **信心備考系統**：就緒度指標、模塊掌握門檻、錯因分類分析、費曼口頭講解、考前信心包
- **AI 學習分析**：本機規則引擎基本分析；可自帶不多於 5 個 AI Agent Key（免費／本地 Agent 優先），傳送前預覽確認
- **無障礙**：大字、高對比、減少動畫、廣東話朗讀、鍵盤快捷鍵
- **第三批加強**：考綱逐點覆蓋審計（官方 Study Guide 39 考點）、Case Study 專項訓練場、PowerShell 判讀專項、概念依賴地圖、5 分鐘微學習、全平台搜尋、信心預測、內容新鮮度標示、里程碑徽章、備份遷移精靈
- **影片總清單＋預備日數規劃**：10 模塊必看／選看影片一頁睇晒（Udemy 已購章節、YouTube 精準搜尋連結、Microsoft Learn），工作量估算器按每日可用分鐘倒推預備日數，太趕誠實建議加日數
- **移動端優化**：iPhone 頂部摺疊首屏見學習內容、底部拇指熱區；iPad 直向抽屜、橫向雙欄
- **雲端同步中心**：進度備份可存入用家個人 Google Drive／OneDrive（系統分享、同步資料夾、或自備 OAuth Client ID 直連，唔收集密碼，備份剔除 AI Key，衝突由用家揀版本）
- **個人化設定中心**：顯示名稱、每日分鐘、提醒、主題字體、起始頁、底部入口自訂、首頁卡片排序、學習偏好，設定隨備份同步
- **第四批加強**：多裝置智能合併（逐欄合併唔怕覆蓋）、錯題變體題（答啱變體先算清零）、語音溫習模式、官方練習分校準閉環、考試日作戰室、導師報告匯出、離線包更新提示、成就分享圖、英文術語強化、考後銜接路線
- **每課 3 個不同行業 Case Reference**：10 課共 30 個原創行業情境，行業篩選、對應考點與常見陷阱
- **筆記十項改善**：快速記、多頁手寫／螢光筆、相片 OCR、語音轉文字、AI 整理、間隔重溫、全文搜尋、匯出分享、同步提示、考前最弱筆記包
- **設定頁集中＋頁面簡化**：全部設定入獨立設定頁、五個主入口（今日／課堂／練習／筆記／設定）、首頁今日大卡、一般／進階模式分清
- **八項學習改善**：今日自動排三節、專注模式、弱點自動補底、Case 難度階梯、全程語音、進度一眼睇、離線溫習包、考前作戰自動切換
- **資源掃描更新（2026-12-21）**：7 條 Microsoft Learn 官方學習路徑＋9 個 MicrosoftLearning 官方免費 Lab，逐模塊直達連結
- **全站無廣告**：無廣告位、無付費去廣告開關

## 點開／點用

- **本機開啟**：下載本倉庫後直接用瀏覽器開 `index.html`，或用任何靜態伺服器託管根目錄。
- **PWA 安裝**：經 HTTPS 託管後，iPhone／iPad 用 Safari「加入主畫面」，Android／桌面 Chrome 可安裝。首次開啟需要網絡，唔係 100% 離線。
- **GitHub Pages 公開網址**：https://matthewksc1219.github.io/az802-interactive-academy/ （main 分支根目錄部署；每個人進度存自己裝置，唔會公開個人進度或 AI Key）

## 進度與私隱

- 考試日期、模塊進度、模擬考成績、錯題本、筆記等全部自動儲存於瀏覽器 `localStorage`，重新開啟自動還原。
- 提供 JSON 匯出／匯入作跨裝置備份（Intel MacBook、iPad、iPhone、Android）；匯出檔剔除 AI Key。
- AI Agent Key 只存用家裝置，絕不上傳後端；無 Key 時本機基本功能照常可用。
- 錄音講解唔上傳；平台唔收集證件或付款資料，報考由用家本人經官方渠道辦理。

## 倉庫結構

```text
index.html                  平台本體（單一檔案 WebApp，含課程內容與互動邏輯）
assets/icon.svg             項目圖示
manifest.webmanifest        PWA 資訊
scripts/automate.py         一鍵流水線：測試 → 密鑰掃描 → 打包 zip → SHA-256 → manifest → 報告
tests/test_platform.py      自動測試（結構、關鍵功能、JS 語法、密鑰掃描）
.github/workflows/build.yml GitHub Actions：push 自動測試與打包 artifact
docs/                       補充文件
CHANGELOG.md                版本更新紀錄
LICENSE                     授權與商標聲明
```

## 開發／驗證

```bash
python3 scripts/automate.py
```

一鍵完成測試、密鑰／私隱掃描、打包 `dist/az802-interactive-academy-v1.4.7.zip`、計算 SHA-256 並生成 manifest。GitHub Actions 喺每次 push 自動跑同一流水線並上載打包 artifact（唔自動出公開 Release）。

## 授權

原創內容以 MIT License 發布，見 [LICENSE](LICENSE)。課程連結指向 Microsoft Learn 等官方資源，版權屬各擁有人；練習題為原創，唔係官方試題。
