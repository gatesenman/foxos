# 狐狸OS（FoxOS）

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

狐狸OS（FoxOS）：面向 AI 智能體團隊的桌面操作系統平臺

**最新發行版:** [v0.3.5-windows-preview](https://github.com/gatesenman/foxos/releases/tag/v0.3.5-windows-preview) (預先發行)

<h1 align="center">狐狸OS（FoxOS）</h1>

給智能體使用的桌面操作系統：真實的桌面與應用、統一的  foxos  命令與 MCP 工具、審計與人工接管、自研隔離環境。

<a href="https://github.com/gatesenman/foxos/releases/tag/v0.3.4-os-preview">下載可引導 ISO</a> ·
<a href="https://github.com/gatesenman/foxos/releases/tag/v0.3.4-windows-preview">Windows 伴侶預覽</a> ·
<a href="#快速開始">快速開始</a> ·
<a href="AGENTS.md">智能體接入</a> ·
<a href="docs/os-test-guide.md">ISO 測試指南</a> ·
<a href="README.en.md">English</a>

這張截圖來自在 QEMU 裏引導的狐狸OS 0.3.4 ISO（Live 會話，`zh_CN`，1920×1080），首次登入彈出的對話框都已關掉。圖裏是真正的 xfwm4 桌面：Whisker「開始」菜單（收藏裏有終端、Thunar、Google Chrome、Mousepad 和「安裝 狐狸OS」）和底部面板（開始、時鐘、人工接管、系統），不是 Electron 裏畫的假桌面。

## 介面截圖

![狐狸OS 真實桌面：XFCE、開始菜單與底欄](docs/screenshots/os-0.3.4-desktop.png)

*狐狸OS 真實桌面：XFCE、開始菜單與底欄*

![終端裏的 foxos 命令](docs/screenshots/os-0.3.4-terminal.png)

*終端裏的 foxos 命令*

![Thunar 文件管理器](docs/screenshots/os-0.3.4-files.png)

*Thunar 文件管理器*

![對話與工具調用](docs/screenshots/bots-ui-chat-after.png)

*對話與工具調用*

![需要你批准](docs/screenshots/bots-ui-approval-after.png)

*需要你批准*

![智能體設定](docs/screenshots/bots-ui-settings-after.png)

*智能體設定*

## 功能特色

- | 領域 | 內容 |
| --- | --- |
| 桌面 | 窗口管理（拖動、縮放、最大化、任務欄）、開始菜單、全局搜尋（應用 + 工作空間文件）、會話還原；無 emoji |
| 程序圖標 | 每個程序顯示它自己的開源項目自帶的圖標：Everything 應用用上遊 `icon-128.png`（MIT 應用隨附，AGPL 應用安裝後從上遊元件讀取）、LibreOffice 用本機安裝的圖標、終端用系統終端圖標、編輯器用 VS Code / Code - OSS 圖標、瀏覽器用 Electron 圖標、ACP 智能體用註冊表 `icon` 字段；狐狸OS 自己的程序（文件、設定、環境、應用中心）保留狐狸OS 風格；線性字體圖標只用於按鈕等控件。來源與許可見 [third-party-icons/NOTICE.md](apps/desktop/src/third-party-icons/NOTICE.md) |
| 內建應用 | 終端（node-pty / ConPTY）、文件管理器、Monaco 編輯器、瀏覽器、應用中心、設定、安裝嚮導、環境 |
| 辦公 | `foxos sheets` / `docs` / `slides` 讀寫標準 .xlsx / .docx / .pptx（公式、原生圖表、表格、備註），LibreOffice 原生窗口打開、求值與匯出 |
| Everything 應用 | 51 個開源應用（9 個分組），本機構建運行；每個應用有從介面實際遍歷出的語義命令（`foxos <應用> <資源> <動作>`），見 [docs/everything-apps.md](docs/everything-apps.md) 與 [docs/operations/](docs/operations/) |
| 智能體 | ACP 客戶端（會話面板、運行位置：宿主或某個環境）、ACP 官方註冊表一鍵安裝、MCP 服務（stdio / Streamable HTTP、令牌、compact / full 工具集） |
| 安全與協作 | 工作空間約束（拒絕 `../`、符號連結逃逸、保留目錄）、JSONL 審計日誌、文件鎖、原子保存與版本、人工接管（`PAUSED`，退出碼 8） |
| 環境 | Linux 命名空間運行時（overlayfs、pivot_root、seccomp、cgroup v2 / rlimit）、`.foxenv` 鏡像、快照、克隆、匯出；Windows：WSL2、Windows Sandbox、Hyper-V；提供者協議；**在線安裝預設系統**（已配好桌面、中文、Node / Bun / Python、ACP 智能體與 foxos 橋的 Debian 12 / Ubuntu 24.04 / 狐狸OS，以及按微軟 / Apple 官方介質自動配置的 Windows 評估版與 macOS，分卷斷點續傳、sha256 校驗），見 [docs/presets.md](docs/presets.md) |
| 多語言 | 簡體中文（預設）與 English：安裝嚮導第一步與設定裏切換，立即生效並保存；`foxos` 命令行、MCP 工具說明與內核錯誤消息跟隨 `--lang` / `FOXOS_LANG`（JSON 字段名與錯誤碼不變）；Windows 安裝程序與 `install.ps1` 中英雙語；Everything 應用通過 Chromium 語言接收狐狸OS 語言，上遊提供中文介面的（spreadsheet）隨之切換，其餘在應用中心標「英文介面」（逐個記錄見 [docs/everything-apps.md](docs/everything-apps.md)）。詞條在 `apps/desktop/src/locales/` 與 `packages/core/foxos/data/locales/` |
| 滾動條 | 不用系統預設滾動條：外殼、所有窗口與 Everything 應用（注入到每個 webview）統一用狐狸OS 細滾動條——軌道透明、平時隱藏、指向或滾動時出現、指向時加寬、拖動時爲強調色，隨深淺色主題變化；Monaco 與終端（xterm）使用相同尺寸與顏色 |

## 執行環境

「環境」應用和 `foxos env` 命令管理隔離環境，詳見 [docs/environments.md](docs/environments.md)：

- **Linux**：自研運行時，無特權使用者命名空間 + overlayfs + pivot_root + seccomp，cgroup v2 可委派時限制資源，否則用 rlimit；工作空間掛載到 `/workspace`；快照、克隆、匯出爲 `.foxenv`；智能體可以在環境裡運行
- **Windows**：一鍵安裝 WSL2 發行版（Ubuntu、Debian、Kali、openSUSE、Fedora、AlmaLinux、Rocky、Oracle Linux、Arch、Alpine…），自動檢測並啓用 WSL；Windows Sandbox；Hyper-V 虛擬機
- **macOS**：Virtualization.framework 後端（程式碼與單元測試，未在硬體驗證）；macOS 來賓按 Apple 許可禁用
- 提供者協議與系統目錄：[docs/environment-provider-protocol.md](docs/environment-provider-protocol.md)；參考項目與許可證核對：[docs/virtualization-references.md](docs/virtualization-references.md)

輕量隔離（`foxos sandbox`）：不建獨立系統，直接用宿主上的工具運行，但只能讀寫工作空間、可選不聯網（Linux Landlock + seccomp，macOS Seatbelt，Windows 受限令牌 / AppContainer + 作業對象）。會話面板「運行位置」可選「輕量沙箱」。見 [docs/sandbox.md](docs/sandbox.md)。

## 安裝

> Linux / macOS：Ubuntu / Debian 用 deb，Fedora / RHEL / openSUSE 用 rpm，其他發行版或沒有 sudo 時裝到 ~/.local

從源碼運行（Linux，Windows 同理）：

```bash
git clone https://github.com/gatesenman/foxos.git && cd foxos
python3 -m venv .venv && .venv/bin/pip install -e 'packages/core[test]'
cd apps/desktop && npm ci && npm start          # 桌面；首次運行會打開安裝嚮導
```

只用命令行：

```bash
export PYTHONPATH=$PWD/packages/core
python3 -m foxos --workspace ~/FoxOS/workspace sheets create 銷售.xlsx
python3 -m foxos --workspace ~/FoxOS/workspace sheets write 銷售.xlsx A1=月份 B1=金額 A2=1月 B2=120 'B3==SUM(B2:B2)'
python3 -m foxos --workspace ~/FoxOS/workspace env install alpine dev && python3 -m foxos env start dev
python3 -m foxos help --json      # 完整能力目錄
```

## 貢獻

歡迎透過 Issue 和 Pull Request 參與，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。安全問題請按 [SECURITY.md](SECURITY.md) 私下回報。參與時請遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全性

請透過 [GitHub Security Advisories](https://github.com/gatesenman/foxos/security/advisories/new) 私下回報安全漏洞，不要在公開 Issue 中回報。詳見 [SECURITY.md](SECURITY.md)。

## 授權條款

本專案使用 MIT 授權條款。詳見 [LICENSE](LICENSE) 檔案。

## 版本检查与更新

- **当前版本**：见本仓库 `package.json` / `VERSION` / 应用关于对话框中的版本号。
- **检查最新版**：打开 [GitHub Releases](https://github.com/gatesenman/foxos/releases/latest)，或在桌面应用中使用 **帮助 → 检查更新…**（若提供）。
- **在线更新**：桌面安装版可从关于/帮助入口下载最新 Release 安装包并打开安装；库与 CLI 请使用对应包管理器或 `git pull` 后按文档重新安装。
- **命令行检查（可选）**：

```bash
curl -s https://api.github.com/repos/gatesenman/foxos/releases/latest | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('tag_name'), d.get('html_url'))"
```

## 版权说明

Copyright © 2026 gaosichun540（ken · https://x.com/gaosichun540）

