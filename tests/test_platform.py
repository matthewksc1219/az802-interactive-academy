#!/usr/bin/env python3
"""AZ802 Interactive Academy 自動測試：結構、關鍵功能、JS 語法、密鑰掃描。"""
import pathlib, re, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
FAIL = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail and not ok else ""))
    if not ok:
        FAIL.append(name)

html_path = ROOT / "index.html"
check("index.html 存在", html_path.is_file())
html = html_path.read_text(encoding="utf-8", errors="strict") if html_path.is_file() else ""
check("HTML doctype 與繁體中文", html.lower().startswith("<!doctype html") and "zh-Hant" in html)
check("檔案大小合理（>50KB）", len(html.encode()) > 50_000, str(len(html.encode())))

for kw in ["AZ-802", "localStorage", "Mod 01", "Mod 10", "模擬", "錯題", "翻卡",
           "影片總清單", "預備日數", "雲端同步", "個人化", "Google Drive", "OneDrive",
           "微學習", "里程碑", "備份遷移", "概念依賴", "全平台搜尋", "信心預測",
           "內容新鮮度", "PowerShell 判讀", "Case Study",
           "智能合併", "錯題變體", "語音溫習", "校準閉環", "作戰室",
           "導師報告", "離線包", "成就分享", "術語強化", "考後銜接",
           "新版本提示", "version.json", "稍後 7 日", "跳過此版本"]:
    check(f"關鍵內容存在：{kw}", kw in html)

for f in ["README.md", "CHANGELOG.md", "LICENSE", ".gitignore",
          "manifest.webmanifest", "assets/icon.svg", "scripts/automate.py", "version.json"]:
    check(f"倉庫檔案存在：{f}", (ROOT / f).is_file())


# 漏 code 檢查：script 標籤配對、頁面可見文字無程式碼（防外部注入截斷 script）
import json as _json
check("script 標籤配對", html.count("<script") == html.count("</script>"),
      f"開 {html.count('<script')} / 閉 {html.count('</script>')}")
visible = re.sub(r"<script.*?</script>", "", html, flags=re.S)
visible = re.sub(r"<style.*?</style>", "", visible, flags=re.S)
code_leaks = [r"function\s+\w+\s*\(", r"var\s+blob\s*=", r"document\.createElement",
              r"URL\.createObjectURL", r"todayStr\(\)", r"viewEncSync"]
leaked = [p for p in code_leaks if re.search(p, visible)]
check("頁面無漏出程式碼文字", not leaked, str(leaked))
_vj = ROOT / "version.json"
check("version.json 版本正確", _vj.is_file() and _json.loads(_vj.read_text(encoding="utf-8")).get("version") == "v14")

# 密鑰 / 私隱掃描：唔可以夾帶真 Key、密碼、私人進度
secret_patterns = [
    r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}", r"github_pat_[A-Za-z0-9_]{20,}",
    r"AKIA[0-9A-Z]{16}", r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----",
    r"(?i)(api[_-]?key|password|passwd|secret)\s*[:=]\s*['\"][^'\"]{12,}['\"]",
    r"[0-9]{10,}-[a-z0-9]{20,}\.apps\.googleusercontent\.com",
]
hits = [p for p in secret_patterns if re.search(p, html)]
check("密鑰掃描乾淨", not hits, str(hits))
check("無個人名字預設", "Kenny" not in html)
check("無廣告網絡標記", "googlesyndication" not in html and "adsbygoogle" not in html)

# 外部連結只准 https
links = re.findall(r'href="(http://[^"]+)"', html)
check("外部連結全部 https", not links, str(links[:3]))

# JS 語法檢查（有 node 先做；抽出 inline script 逐段 --check）
node = shutil.which("node")
scripts = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", html, re.S)
check("有 inline script", len(scripts) > 0, str(len(scripts)))
if node and scripts:
    bad = 0
    for i, code in enumerate(scripts):
        if not code.strip():
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as t:
            t.write(code); tmp = t.name
        r = subprocess.run([node, "--check", tmp], capture_output=True, text=True)
        pathlib.Path(tmp).unlink(missing_ok=True)
        if r.returncode != 0:
            bad += 1
            print(f"  script#{i} 語法錯誤：{r.stderr.strip()[:200]}")
    check("JS 語法全部通過", bad == 0, f"{bad} 段失敗")
else:
    print("SKIP JS 語法檢查（無 node）")

print(f"\n結果：{'全部通過' if not FAIL else '失敗 ' + str(len(FAIL)) + ' 項：' + ', '.join(FAIL)}")
sys.exit(1 if FAIL else 0)
