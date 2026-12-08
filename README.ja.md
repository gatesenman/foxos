# FoxOS（狐狸OS）

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

AI エージェントチーム向けデスクトップ OS プラットフォーム

**最新リリース:** [v0.3.5-windows-preview](https://github.com/gatesenman/foxos/releases/tag/v0.3.5-windows-preview) (プレリリース)

<h1 align="center">FoxOS（狐狸OS）</h1>

エージェント向けのデスクトップオペレーティングシステム：本物のデスクトップアプリ、すべてを扱う一つの foxos コマンドラインと MCP ツールセット、監査ログと人間の引き継ぎ、自前の隔離層。

中文  ·  起動可能な ISO  ·  Windows コンパニオンのプレビュー  ·  ISO 試験ガイド  ·  AGENTS.md

このスクリーンショットは、QEMU で起動した FoxOS 0.3.4 ISO（ライブセッション、`zh_CN`、1920×1080）からのもので、初回ログインのダイアログは閉じてあります。本物の xfwm4 デスクトップを写しています：Whisker の「开始」メニュー（お気に入り：端末、Thunar、Google Chrome、Mousepad、「安装 狐狸OS」）と下部パネル（Start、時計、Take over、System）。描いた Electron の偽デスクトップではありません。

## スクリーンショット

![FoxOS デスクトップ：XFCE、スタートメニュー、下部パネル](docs/screenshots/os-0.3.4-desktop.png)

*FoxOS デスクトップ：XFCE、スタートメニュー、下部パネル*

![端末での foxos コマンド](docs/screenshots/os-0.3.4-terminal.png)

*端末での foxos コマンド*

![Thunar ファイルマネージャ](docs/screenshots/os-0.3.4-files.png)

*Thunar ファイルマネージャ*

![チャットとツール呼び出し](docs/screenshots/bots-ui-chat-after.png)

*チャットとツール呼び出し*

![承認の案内](docs/screenshots/bots-ui-approval-after.png)

*承認の案内*

![ボット設定](docs/screenshots/bots-ui-settings-after.png)

*ボット設定*

## 機能

- | 領域 | 内容 |
| --- | --- |
| デスクトップ | ウィンドウ管理（ドラッグ、拡大縮小、最大化、タスクバー）、スタートメニュー、グローバル検索（アプリ + ワークスペースのファイル）、セッション復元。絵文字なし |
| プログラムアイコン | 各プログラムは、それぞれのオープンソースプロジェクト同梱のアイコンを表示します。Everything アプリは上流の `icon-128.png`（MIT アプリは同梱、AGPL アプリはインストール後に上流コンポーネントから読み取り）、LibreOffice は本機インストールのアイコン、端末はシステム端末のアイコン、編集器は VS Code / Code - OSS のアイコン、ブラウザは Electron のアイコン、ACP エージェントは登録表の `icon` フィールド。狐狸OS 自身のプログラム（ファイル、設定、環境、アプリセンター）は狐狸OS のスタイルを保ちます。線形フォントアイコンはボタンなどのコントロールにのみ使います。出典と許諾は [third-party-icons/NOTICE.md](apps/desktop/src/third-party-icons/NOTICE.md) |
| 内蔵アプリ | 端末（node-pty / ConPTY）、ファイルマネージャ、Monaco 編集器、ブラウザ、アプリセンター、設定、インストールウィザード、環境 |
| オフィス | `foxos sheets` / `docs` / `slides` が標準の .xlsx / .docx / .pptx を読み書き（数式、ネイティブ図表、表、メモ）。LibreOffice はネイティブウィンドウで開き、評価と書き出しをします |
| Everything アプリ | 51 のオープンソースアプリ（9 グループ）を本機で構築して実行。各アプリには、界面を実際にたどって得た意味コマンド（`foxos <アプリ> <資源> <動作>`）があります。[docs/everything-apps.md](docs/everything-apps.md) と [docs/operations/](docs/operations/) を参照 |
| エージェント | ACP クライアント（セッションパネル、実行位置：ホストまたはある環境）、ACP 公式登録表からのワンクリックインストール、MCP サービス（stdio / Streamable HTTP、トークン、compact / full ツールセット） |
| 安全と協調 | ワークスペースの制約（`../` の拒否、シンボリックリンク脱出、予約ディレクトリ）、JSONL 監査ログ、ファイルロック、原子的保存と版、人手の接管（`PAUSED`、終了コード 8） |
| 環境 | Linux 名前空間ランタイム（overlayfs、pivot_root、seccomp、cgroup v2 / rlimit）、`.foxenv` イメージ、スナップショット、クローン、書き出し。Windows：WSL2、Windows Sandbox、Hyper-V。プロバイダプロトコル。**オンラインインストールのプリセットシステム**（デスクトップ、中国語、Node / Bun / Python、ACP エージェント、foxos ブリッジをすでに整えた Debian 12 / Ubuntu 24.04 / 狐狸OS、およびマイクロソフト / Apple 公式媒体から自動設定する Windows 評価版と macOS。分割ボリュームの再開と sha256 検証）。詳しくは [docs/presets.md](docs/presets.md) |
| 多言語 | 簡体字中国語（既定）と English。インストールウィザードの最初の一歩と設定で切り替え、直ちに有効になり保存されます。`foxos` コマンド行、MCP ツール説明、カーネルのエラーメッセージは `--lang` / `FOXOS_LANG` に従います（JSON のフィールド名とエラーコードは変わりません）。Windows インストーラーと `install.ps1` は中英バイリンガル。Everything アプリは Chromium の言語で狐狸OS の言語を受け取り、上流が中国語界面を出すもの（spreadsheet）はそれに合わせて切り替わり、それ以外はアプリセンターで「英語界面」と標示します（アプリごとの記録は [docs/everything-apps.md](docs/everything-apps.md)）。文言は `apps/desktop/src/locales/` と `packages/core/foxos/data/locales/` にあります |
| スクロールバー | システムの既定スクロールバーは使いません。シェル、すべてのウィンドウ、Everything アプリ（各 webview に注入）で、狐狸OS の細いスクロールバーを統一します。軌道は透明、普段は隠れ、指すかスクロールすると現れ、指すと太くなり、ドラッグ中は強調色、明暗テーマに従います。Monaco と端末（xterm）は同じ寸法と色を使います |

## 動作環境

「環境」アプリと `foxos env` コマンドが分離環境を管理します。詳しくは [docs/environments.md](docs/environments.md)：

- **Linux**：自作ランタイム。非特権ユーザー名前空間 + overlayfs + pivot_root + seccomp。cgroup v2 を委譲できるときは資源を制限し、できなければ rlimit を使います。ワークスペースは `/workspace` にマウント。スナップショット、クローン、`.foxenv` への書き出し。エージェントは環境内で実行できます。
- **Windows**：WSL2 ディストリビューション（Ubuntu、Debian、Kali、openSUSE、Fedora、AlmaLinux、Rocky、Oracle Linux、Arch、Alpine…）のワンクリックインストール。WSL を自動検出して有効化。Windows Sandbox。Hyper-V 仮想マシン。
- **macOS**：Virtualization.framework バックエンド（コードと単体テスト。ハードウェアでは未検証）。macOS ゲストは Apple の許諾により無効です。
- プロバイダプロトコルとシステムカタログ：[docs/environment-provider-protocol.md](docs/environment-provider-protocol.md)。参考プロジェクトとライセンス確認：[docs/virtualization-references.md](docs/virtualization-references.md)。

軽量分離（`foxos sandbox`）：独立したシステムは作らず、ホスト上のツールを直接使いますが、読み書きできるのはワークスペースのみで、ネットを切ることもできます（Linux Landlock + seccomp、macOS Seatbelt、Windows の制限付きトークン / AppContainer + ジョブオブジェクト）。セッションパネルの「実行位置」で「軽量サンドボックス」を選べます。詳しくは [docs/sandbox.md](docs/sandbox.md)。

## インストール

> Linux / macOS：Ubuntu / Debian では deb、Fedora / RHEL / openSUSE では rpm、それ以外または sudo なしでは ~/.local

```bash
git clone https://github.com/gatesenman/foxos.git && cd foxos
python3 -m venv .venv && .venv/bin/pip install -e 'packages/core[test]'
cd apps/desktop && npm ci && npm start
```

## 貢献

Issue とプルリクエストを歓迎します。詳細は [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。 [SECURITY.md](SECURITY.md) がある場合は、その手順に従ってセキュリティ問題を非公開で報告し、参加時は [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) を守ってください。

## ライセンス

このリポジトリには LICENSE ファイルがなく、ライセンスは未指定です。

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

