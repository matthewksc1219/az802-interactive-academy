# 同步流程（平台更新 → GitHub）

平台每次更新後，按以下流程同步本倉庫，唔使逐次問批准：

1. 匯出平台最新版單檔 HTML，覆蓋 `index.html`（唔好同步製作中嘅舊版）。
2. 私隱清理：公開版唔夾帶個人名字預設、進度、考試日期、API Key、OAuth Client ID 或密碼。
3. 更新 `CHANGELOG.md` 與版本號（README、manifest、`scripts/automate.py` 內 VERSION、workflow artifact 名一致）。
4. 跑 `python3 scripts/automate.py`：測試、密鑰／私隱掃描、打包、SHA-256、manifest。
5. 掃描乾淨先上載 GitHub；push 後 GitHub Actions 自動測試打包。
6. Actions 成功先保持／設定公開；失敗保持私人並修復，唔出公開 Release。
7. GitHub Pages 由 main 分支根目錄部署，公開網址：https://matthewksc1219.github.io/az802-interactive-academy/
   每次同步後實測網址開到最新版（標題／首頁內容），唔部署去 Cloudflare。

上載前鐵律：唔夾帶 API Key、Client ID、密碼、個人進度／考試日期等私人資料；資源只收官方可信免費／已購，嚴禁 exam dumps。
