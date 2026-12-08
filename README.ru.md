# FoxOS

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Русский**

Платформа настольной ОС для команд ИИ-агентов

**Последний выпуск:** [v0.3.5-windows-preview](https://github.com/gatesenman/foxos/releases/tag/v0.3.5-windows-preview) (предварительный выпуск)

<h1 align="center">FoxOS (狐狸OS)</h1>

Настольная операционная система для агентов: настоящие настольные приложения, одна командная строка foxos и набор инструментов MCP для всего, журнал аудита и передача управления человеку, а также собственный слой изоляции.

中文  ·  Загрузочный ISO  ·  Предпросмотр Windows-спутника  ·  Руководство по проверке ISO  ·  AGENTS.md

Этот снимок сделан с ISO FoxOS 0.3.4, загруженного в QEMU (живой сеанс, `zh_CN`, 1920×1080), с закрытыми диалогами первого входа. Показан настоящий рабочий стол xfwm4: меню Whisker «开始» (избранное: терминал, Thunar, Google Chrome, Mousepad, «安装 狐狸OS») и нижняя панель (Start, часы, Take over, System), а не нарисованный поддельный рабочий стол Electron.

## Снимки экрана

![Рабочий стол FoxOS: XFCE, меню «Пуск» и нижняя панель](docs/screenshots/os-0.3.4-desktop.png)

*Рабочий стол FoxOS: XFCE, меню «Пуск» и нижняя панель*

![Команды foxos в терминале](docs/screenshots/os-0.3.4-terminal.png)

*Команды foxos в терминале*

![Файловый менеджер Thunar](docs/screenshots/os-0.3.4-files.png)

*Файловый менеджер Thunar*

![Чат и вызовы инструментов](docs/screenshots/bots-ui-chat-after.png)

*Чат и вызовы инструментов*

![Запрос на утверждение](docs/screenshots/bots-ui-approval-after.png)

*Запрос на утверждение*

![Настройки бота](docs/screenshots/bots-ui-settings-after.png)

*Настройки бота*

## Возможности

- | Область | Содержание |
| --- | --- |
| Рабочий стол | Управление окнами (перетаскивание, размер, разворот, панель задач), меню «Пуск», глобальный поиск (приложения + файлы рабочего пространства), восстановление сессии; без эмодзи |
| Значки программ | Каждая программа показывает значок, поставляемый со своим открытым проектом: приложения Everything используют исходный `icon-128.png` (у MIT-приложений он прилагается; у AGPL после установки читается из исходного компонента), LibreOffice — значок локальной установки, терминал — системный значок терминала, редактор — значок VS Code / Code - OSS, браузер — значок Electron, агенты ACP — поле `icon` реестра. Собственные программы FoxOS (Файлы, Настройки, Среды, Центр приложений) сохраняют стиль FoxOS. Линейные шрифтовые значки используются только для элементов вроде кнопок. Источники и лицензии — в [third-party-icons/NOTICE.md](apps/desktop/src/third-party-icons/NOTICE.md) |
| Встроенные приложения | Терминал (node-pty / ConPTY), файловый менеджер, редактор Monaco, браузер, Центр приложений, Настройки, мастер установки, Среды |
| Офис | `foxos sheets` / `docs` / `slides` читают и пишут стандартные .xlsx / .docx / .pptx (формулы, собственные диаграммы, таблицы, заметки). LibreOffice открывается в собственном окне, вычисляет и экспортирует |
| Приложения Everything | 51 открытое приложение (9 групп), собираются и запускаются на этом компьютере. У каждого есть семантические команды, полученные обходом реального интерфейса (`foxos <приложение> <ресурс> <действие>`); см. [docs/everything-apps.md](docs/everything-apps.md) и [docs/operations/](docs/operations/) |
| Агенты | Клиент ACP (панель сессии, место выполнения: узел или какая-либо среда), установка в один клик из официального реестра ACP, службы MCP (stdio / Streamable HTTP, токены, наборы инструментов compact / full) |
| Безопасность и совместная работа | Ограничения рабочего пространства (отказ `../`, побег по символической ссылке, зарезервированные каталоги), журнал аудита JSONL, файловые блокировки, атомарное сохранение и версии, ручное взятие управления (`PAUSED`, код выхода 8) |
| Среды | Среда выполнения пространств имён Linux (overlayfs, pivot_root, seccomp, cgroup v2 / rlimit), образы `.foxenv`, снимки, клоны, экспорт; в Windows: WSL2, Windows Sandbox, Hyper-V; протокол поставщиков; **предустановки систем для сетевой установки** (Debian 12 / Ubuntu 24.04 / FoxOS уже с рабочим столом, китайским языком, Node / Bun / Python, агентами ACP и мостом foxos, а также ознакомительная Windows и macOS, автоматически настраиваемые с официальных носителей Microsoft / Apple, с докачкой по частям тома и проверкой sha256); см. [docs/presets.md](docs/presets.md) |
| Языки | Упрощённый китайский (по умолчанию) и английский: переключение на первом шаге мастера установки и в Настройках; изменение вступает в силу сразу и сохраняется. Командная строка `foxos`, описания инструментов MCP и сообщения об ошибках ядра следуют `--lang` / `FOXOS_LANG` (имена полей JSON и коды ошибок не меняются). Установщик Windows и `install.ps1` двуязычны (китайский и английский). Приложения Everything получают язык FoxOS через язык Chromium; исходные приложения с китайским интерфейсом (spreadsheet) переключаются вместе с ним, остальные в Центре приложений помечены как «английский интерфейс» (записи по приложениям — в [docs/everything-apps.md](docs/everything-apps.md)). Строки находятся в `apps/desktop/src/locales/` и `packages/core/foxos/data/locales/` |
| Полосы прокрутки | Системная полоса по умолчанию не используется. Оболочка, все окна и приложения Everything (внедряются в каждый webview) используют тонкую полосу FoxOS: прозрачная дорожка, в покое скрыта, появляется при наведении или прокрутке, при наведении шире, при перетаскивании акцентный цвет, следует светлой или тёмной теме. Monaco и терминал (xterm) используют тот же размер и те же цвета |

## Требования

Приложение «Среды» и команда `foxos env` управляют изолированными средами. См. [docs/environments.md](docs/environments.md):

- **Linux**: собственная среда выполнения, непривилегированные пользовательские пространства имён + overlayfs + pivot_root + seccomp. Если cgroup v2 можно делегировать, ресурсы ограничиваются, иначе используется rlimit. Рабочее пространство монтируется в `/workspace`. Есть снимок, клонирование и экспорт в `.foxenv`; агенты могут работать внутри среды.
- **Windows**: установка дистрибутивов WSL2 в один клик (Ubuntu, Debian, Kali, openSUSE, Fedora, AlmaLinux, Rocky, Oracle Linux, Arch, Alpine…), с автоматическим обнаружением и включением WSL; Windows Sandbox; виртуальные машины Hyper-V.
- **macOS**: серверная часть Virtualization.framework (код и модульные тесты; на оборудовании не проверено). Гостевые macOS отключены согласно лицензии Apple.
- Протокол поставщиков и каталог систем: [docs/environment-provider-protocol.md](docs/environment-provider-protocol.md). Эталонные проекты и проверка лицензий: [docs/virtualization-references.md](docs/virtualization-references.md).

Лёгкая изоляция (`foxos sandbox`): отдельная система не создаётся. Инструменты узла используются напрямую, но читать и писать можно только рабочее пространство, а сеть можно по желанию отключить (Linux Landlock + seccomp, macOS Seatbelt, ограниченный токен Windows / AppContainer + объект задания). В «месте выполнения» панели сессии можно выбрать «лёгкую песочницу». См. [docs/sandbox.md](docs/sandbox.md).

## Установка

> Linux / macOS: deb в Ubuntu / Debian, rpm в Fedora / RHEL / openSUSE, ~/.local в остальных случаях или без sudo

```bash
git clone https://github.com/gatesenman/foxos.git && cd foxos
python3 -m venv .venv && .venv/bin/pip install -e 'packages/core[test]'
cd apps/desktop && npm ci && npm start
```

## Участие

Приветствуются обращения и запросы на слияние. См. [CONTRIBUTING.md](CONTRIBUTING.md). Если есть [SECURITY.md](SECURITY.md), сообщайте о проблемах безопасности конфиденциально по описанной там процедуре и соблюдайте [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Лицензия

В этом репозитории нет файла LICENSE, поэтому лицензия не указана.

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

