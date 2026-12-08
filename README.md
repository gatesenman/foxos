# FoxOS

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Desktop OS platform for AI agent teams

**Latest release:** [v0.3.5-windows-preview](https://github.com/gatesenman/foxos/releases/tag/v0.3.5-windows-preview) (pre-release)

<h1 align="center">FoxOS (狐狸OS)</h1>

A desktop operating system for agents: real desktop apps, one  foxos  command line and MCP tool set for everything, audit log and human takeover, and a home-grown isolation layer.

中文  ·  Bootable ISO  ·  Windows companion preview  ·  ISO test guide  ·  AGENTS.md

This screenshot is from the FoxOS 0.3.4 ISO booted in QEMU (live session, `zh_CN`, 1920×1080), with the first-login dialogs closed. It shows the real xfwm4 desktop: the Whisker "开始" menu (favorites: terminal, Thunar, Google Chrome, Mousepad, "安装 狐狸OS") and the bottom panel (Start, clock, Take over, System), not a painted Electron fake desktop.

## Screenshots

![FoxOS desktop: XFCE, start menu and bottom panel](docs/screenshots/os-0.3.4-desktop.png)

*FoxOS desktop: XFCE, start menu and bottom panel*

![foxos commands in a terminal](docs/screenshots/os-0.3.4-terminal.png)

*foxos commands in a terminal*

![Thunar file manager](docs/screenshots/os-0.3.4-files.png)

*Thunar file manager*

![Chat and tool calls](docs/screenshots/bots-ui-chat-after.png)

*Chat and tool calls*

![Approval prompt](docs/screenshots/bots-ui-approval-after.png)

*Approval prompt*

![Bot settings](docs/screenshots/bots-ui-settings-after.png)

*Bot settings*

## Features

- | Area | Contents |
| --- | --- |
| Desktop | Window management (drag, resize, maximize, taskbar), Start menu, global search (apps + workspace files), session restore; no emoji |
| App icons | Each program shows the icon that ships with its own open-source project: the Everything apps use the upstream `icon-128.png` (bundled with MIT apps; for AGPL apps it is read from the upstream component after install), LibreOffice uses the icon from the local install, the terminal uses the system terminal icon, the editor uses the VS Code / Code - OSS icon, the browser uses the Electron icon, and ACP agents use the registry `icon` field. FoxOS’s own programs (Files, Settings, Environments, App Center) keep the FoxOS look. Linear font icons are used only for controls such as buttons. Sources and licenses are in [third-party-icons/NOTICE.md](apps/desktop/src/third-party-icons/NOTICE.md) |
| Built-in apps | Terminal (node-pty / ConPTY), file manager, Monaco editor, browser, App Center, Settings, setup wizard, Environments |
| Office | `foxos sheets` / `docs` / `slides` read and write standard .xlsx / .docx / .pptx (formulas, native charts, tables, notes). LibreOffice opens in a native window, evaluates, and exports |
| Everything apps | 51 open-source apps (9 groups), built and run on this machine. Each app has semantic commands walked from the actual UI (`foxos <app> <resource> <action>`); see [docs/everything-apps.md](docs/everything-apps.md) and [docs/operations/](docs/operations/) |
| Agents | ACP client (session panel, run location: the host or an environment), one-click install from the official ACP registry, MCP services (stdio / Streamable HTTP, tokens, compact / full toolsets) |
| Security and collaboration | Workspace constraints (reject `../`, symlink escape, reserved directories), JSONL audit log, file locks, atomic save and versions, human takeover (`PAUSED`, exit code 8) |
| Environments | Linux namespace runtime (overlayfs, pivot_root, seccomp, cgroup v2 / rlimit), `.foxenv` images, snapshots, clones, export; on Windows: WSL2, Windows Sandbox, Hyper-V; a provider protocol; **online-install preset systems** (Debian 12 / Ubuntu 24.04 / FoxOS already set up with a desktop, Chinese, Node / Bun / Python, ACP agents, and a foxos bridge, plus Windows evaluation and macOS automatically configured from official Microsoft / Apple media, with split-volume resume and sha256 checks); see [docs/presets.md](docs/presets.md) |
| Languages | Simplified Chinese (default) and English: switch in the first step of the setup wizard and in Settings; the change takes effect immediately and is saved. The `foxos` CLI, MCP tool descriptions, and kernel error messages follow `--lang` / `FOXOS_LANG` (JSON field names and error codes stay the same). The Windows installer and `install.ps1` are bilingual in Chinese and English. Everything apps receive the FoxOS language through the Chromium language; upstream apps that ship a Chinese UI (spreadsheet) switch with it, and the rest are labeled “English UI” in App Center (per-app notes are in [docs/everything-apps.md](docs/everything-apps.md)). Strings live in `apps/desktop/src/locales/` and `packages/core/foxos/data/locales/` |
| Scrollbars | The system default scrollbar is not used. The shell, every window, and the Everything apps (injected into each webview) share a thin FoxOS scrollbar: a transparent track, hidden at rest, shown on hover or scroll, wider on hover, an accent color while dragging, and it follows the light or dark theme. Monaco and the terminal (xterm) use the same size and colors |

## Requirements

The Environments app and the `foxos env` command manage isolated environments. See [docs/environments.md](docs/environments.md):

- **Linux**: a custom runtime with unprivileged user namespaces + overlayfs + pivot_root + seccomp. When cgroup v2 can be delegated it limits resources, otherwise rlimit is used. The workspace is mounted at `/workspace`. Snapshot, clone, and export to `.foxenv` are supported, and agents can run inside an environment.
- **Windows**: one-click install of WSL2 distributions (Ubuntu, Debian, Kali, openSUSE, Fedora, AlmaLinux, Rocky, Oracle Linux, Arch, Alpine, and more), with automatic detection and enabling of WSL; Windows Sandbox; Hyper-V virtual machines.
- **macOS**: a Virtualization.framework backend (code and unit tests; not verified on hardware). macOS guests are disabled under Apple’s license terms.
- Provider protocol and system catalog: [docs/environment-provider-protocol.md](docs/environment-provider-protocol.md). Reference projects and license checks: [docs/virtualization-references.md](docs/virtualization-references.md).

Lightweight isolation (`foxos sandbox`): no separate system is created. Tools on the host are used directly, but they can only read and write the workspace, and networking can optionally be turned off (Linux Landlock + seccomp, macOS Seatbelt, Windows restricted token / AppContainer + job object). The session panel’s “run location” can be set to “lightweight sandbox.” See [docs/sandbox.md](docs/sandbox.md).

## Installation

> Linux / macOS: deb on Ubuntu / Debian, rpm on Fedora / RHEL / openSUSE, ~/.local elsewhere or without sudo

```bash
git clone https://github.com/gatesenman/foxos.git && cd foxos
python3 -m venv .venv && .venv/bin/pip install -e 'packages/core[test]'
cd apps/desktop && npm ci && npm start
```

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security issues privately as described in [SECURITY.md](SECURITY.md), and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) when participating.

## Security

Please report vulnerabilities privately via [GitHub Security Advisories](https://github.com/gatesenman/foxos/security/advisories/new). Do not open public issues for security reports. See [SECURITY.md](SECURITY.md).

## License

This project is licensed under the MIT license. See the [LICENSE](LICENSE) file for details.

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

