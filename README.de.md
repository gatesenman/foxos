# FoxOS

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Русский](README.ru.md)

Desktop-Betriebssystemplattform für KI-Agententeams

**Aktuelle Version:** [v0.3.5-windows-preview](https://github.com/gatesenman/foxos/releases/tag/v0.3.5-windows-preview) (Vorabversion)

<h1 align="center">FoxOS (狐狸OS)</h1>

Ein Desktop-Betriebssystem für Agenten: echte Desktop-Apps, eine einzige foxos-Befehlszeile und ein MCP-Werkzeugsatz für alles, Prüfungsprotokoll und menschliche Übernahme, und eine selbst entwickelte Isolationsschicht.

中文  ·  Startfähiges ISO  ·  Vorschau des Windows-Begleiters  ·  ISO-Testleitfaden  ·  AGENTS.md

Dieses Bildschirmfoto stammt vom in QEMU gestarteten FoxOS-0.3.4-ISO (Live-Sitzung, `zh_CN`, 1920×1080), mit geschlossenen Dialogen der ersten Anmeldung. Es zeigt den echten xfwm4-Desktop: das Whisker-Menü „开始“ (Favoriten: Terminal, Thunar, Google Chrome, Mousepad, „安装 狐狸OS“) und die untere Leiste (Start, Uhr, Take over, System), keinen gemalten falschen Electron-Desktop.

## Screenshots

![FoxOS-Desktop: XFCE, Startmenü und untere Leiste](docs/screenshots/os-0.3.4-desktop.png)

*FoxOS-Desktop: XFCE, Startmenü und untere Leiste*

![foxos-Befehle in einem Terminal](docs/screenshots/os-0.3.4-terminal.png)

*foxos-Befehle in einem Terminal*

![Thunar-Dateimanager](docs/screenshots/os-0.3.4-files.png)

*Thunar-Dateimanager*

![Chat und Werkzeugaufrufe](docs/screenshots/bots-ui-chat-after.png)

*Chat und Werkzeugaufrufe*

![Freigabeaufforderung](docs/screenshots/bots-ui-approval-after.png)

*Freigabeaufforderung*

![Bot-Einstellungen](docs/screenshots/bots-ui-settings-after.png)

*Bot-Einstellungen*

## Funktionen

- | Bereich | Inhalt |
| --- | --- |
| Desktop | Fensterverwaltung (Ziehen, Größe ändern, Maximieren, Taskleiste), Startmenü, globale Suche (Apps + Arbeitsbereichsdateien), Sitzungswiederherstellung; kein Emoji |
| Programmsymbole | Jedes Programm zeigt das Symbol, das mit dem jeweiligen Open-Source-Projekt mitgeliefert wird: Die Everything-Apps nutzen das vorgeschaltete `icon-128.png` (bei MIT-Apps beigelegt; bei AGPL-Apps nach der Installation aus der vorgeschalteten Komponente gelesen), LibreOffice das Symbol der lokalen Installation, das Terminal das System-Terminalsymbol, der Editor das von VS Code / Code - OSS, der Browser das von Electron und ACP-Agenten das Feld `icon` der Registrierung. Eigene FoxOS-Programme (Dateien, Einstellungen, Umgebungen, App-Center) behalten das FoxOS-Aussehen. Lineare Schrift-Icons dienen nur Steuerelementen wie Schaltflächen. Quellen und Lizenzen stehen in [third-party-icons/NOTICE.md](apps/desktop/src/third-party-icons/NOTICE.md) |
| Eingebaute Apps | Terminal (node-pty / ConPTY), Dateimanager, Monaco-Editor, Browser, App-Center, Einstellungen, Installationsassistent, Umgebungen |
| Büro | `foxos sheets` / `docs` / `slides` lesen und schreiben Standard-.xlsx / .docx / .pptx (Formeln, native Diagramme, Tabellen, Notizen). LibreOffice öffnet in einem nativen Fenster, wertet aus und exportiert |
| Everything-Apps | 51 Open-Source-Apps (9 Gruppen), auf diesem Rechner gebaut und ausgeführt. Jede App hat semantische Befehle, die aus der tatsächlichen Oberfläche abgegangen wurden (`foxos <App> <Ressource> <Aktion>`); siehe [docs/everything-apps.md](docs/everything-apps.md) und [docs/operations/](docs/operations/) |
| Agenten | ACP-Client (Sitzungsbereich, Ausführungsort: der Wirt oder eine Umgebung), Ein-Klick-Installation aus der offiziellen ACP-Registrierung, MCP-Dienste (stdio / Streamable HTTP, Token, compact- / full-Werkzeugsätze) |
| Sicherheit und Zusammenarbeit | Arbeitsbereichsbeschränkungen (Ablehnung von `../`, Symlink-Ausbruch, reservierte Verzeichnisse), JSONL-Prüfprotokoll, Dateisperren, atomares Speichern und Versionen, menschliche Übernahme (`PAUSED`, Exitcode 8) |
| Umgebungen | Linux-Namensraum-Laufzeit (overlayfs, pivot_root, seccomp, cgroup v2 / rlimit), `.foxenv`-Abbilder, Momentaufnahmen, Klone, Export; unter Windows: WSL2, Windows Sandbox, Hyper-V; ein Anbieterprotokoll; **Online-Installations-Vorlagensysteme** (Debian 12 / Ubuntu 24.04 / FoxOS bereits mit Desktop, Chinesisch, Node / Bun / Python, ACP-Agenten und einer foxos-Brücke eingerichtet, plus Windows-Evaluierung und macOS, automatisch aus offiziellen Microsoft- / Apple-Medien konfiguriert, mit Wiederaufnahme geteilter Volumes und sha256-Prüfung); siehe [docs/presets.md](docs/presets.md) |
| Sprachen | Vereinfachtes Chinesisch (Standard) und Englisch: Wechsel im ersten Schritt des Assistenten und in den Einstellungen; die Änderung gilt sofort und wird gespeichert. Die `foxos`-Kommandozeile, MCP-Werkzeugbeschreibungen und Kernfehlertexte folgen `--lang` / `FOXOS_LANG` (JSON-Feldnamen und Fehlercodes bleiben gleich). Der Windows-Installer und `install.ps1` sind zweisprachig Chinesisch/Englisch. Everything-Apps empfangen die FoxOS-Sprache über die Chromium-Sprache; vorgeschaltete Apps mit chinesischer Oberfläche (spreadsheet) wechseln mit, die übrigen sind im App-Center mit „englische Oberfläche“ gekennzeichnet (pro App in [docs/everything-apps.md](docs/everything-apps.md)). Zeichenketten stehen in `apps/desktop/src/locales/` und `packages/core/foxos/data/locales/` |
| Bildlaufleisten | Die System-Standardleiste wird nicht verwendet. Die Hülle, alle Fenster und die Everything-Apps (in jedes Webview injiziert) teilen eine dünne FoxOS-Bildlaufleiste: transparente Spur, im Ruhezustand verborgen, sichtbar beim Zeigen oder Rollen, breiter beim Zeigen, Akzentfarbe beim Ziehen, und sie folgt dem hellen oder dunklen Thema. Monaco und das Terminal (xterm) nutzen dieselbe Größe und Farbe |

## Voraussetzungen

Die App „Umgebungen“ und der Befehl `foxos env` verwalten isolierte Umgebungen. Siehe [docs/environments.md](docs/environments.md):

- **Linux**: eine eigene Laufzeit mit unprivilegierten Benutzernamensräumen + overlayfs + pivot_root + seccomp. Kann cgroup v2 delegiert werden, werden Ressourcen begrenzt, sonst wird rlimit genutzt. Der Arbeitsbereich wird unter `/workspace` eingehängt. Momentaufnahme, Klonen und Export nach `.foxenv` werden unterstützt, und Agenten können in einer Umgebung laufen.
- **Windows**: Ein-Klick-Installation von WSL2-Distributionen (Ubuntu, Debian, Kali, openSUSE, Fedora, AlmaLinux, Rocky, Oracle Linux, Arch, Alpine …), mit automatischer Erkennung und Aktivierung von WSL; Windows Sandbox; Hyper-V-Virtuelle Maschinen.
- **macOS**: ein Virtualization.framework-Backend (Code und Unit-Tests; nicht auf Hardware geprüft). macOS-Gäste sind nach der Apple-Lizenz deaktiviert.
- Anbieterprotokoll und Systemkatalog: [docs/environment-provider-protocol.md](docs/environment-provider-protocol.md). Referenzprojekte und Lizenzprüfung: [docs/virtualization-references.md](docs/virtualization-references.md).

Leichte Isolierung (`foxos sandbox`): Es wird kein eigenes System angelegt. Werkzeuge auf dem Wirt werden direkt genutzt, dürfen aber nur den Arbeitsbereich lesen und schreiben, und das Netz kann optional ausgeschaltet werden (Linux Landlock + seccomp, macOS Seatbelt, eingeschränktes Windows-Token / AppContainer + Auftragsobjekt). Als „Ausführungsort“ im Sitzungsbereich kann „leichte Sandbox“ gewählt werden. Siehe [docs/sandbox.md](docs/sandbox.md).

## Installation

> Linux / macOS: deb unter Ubuntu / Debian, rpm unter Fedora / RHEL / openSUSE, ~/.local andernorts oder ohne sudo

```bash
git clone https://github.com/gatesenman/foxos.git && cd foxos
python3 -m venv .venv && .venv/bin/pip install -e 'packages/core[test]'
cd apps/desktop && npm ci && npm start
```

## Mitwirken

Issues und Pull Requests sind willkommen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md). Falls [SECURITY.md](SECURITY.md) vorhanden ist, melden Sie Sicherheitsprobleme vertraulich gemäß dieser Datei, und halten Sie sich beim Mitwirken an [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Lizenz

Dieses Repository enthält keine LICENSE-Datei; die Lizenz ist daher nicht angegeben.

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

