# FoxOS（狐狸OS）

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

AI 에이전트 팀을 위한 데스크톱 OS 플랫폼

**최신 릴리스:** [v0.3.5-windows-preview](https://github.com/gatesenman/foxos/releases/tag/v0.3.5-windows-preview) (미리 보기 릴리스)

<h1 align="center">FoxOS(狐狸OS)</h1>

에이전트를 위한 데스크톱 운영 체제: 실제 데스크톱 앱, 모든 것을 다루는 하나의 foxos 명령줄과 MCP 도구 모음, 감사 로그와 인간 인수, 자체 격리 계층.

中文  ·  부팅 가능한 ISO  ·  Windows 동반 미리보기  ·  ISO 시험 안내  ·  AGENTS.md

이 스크린샷은 QEMU에서 부팅한 FoxOS 0.3.4 ISO(라이브 세션, `zh_CN`, 1920×1080)에서 찍은 것이며, 첫 로그인 대화 상자는 닫혀 있습니다. 실제 xfwm4 데스크톱을 보여 줍니다: Whisker의 「开始」 메뉴(즐겨찾기: 터미널, Thunar, Google Chrome, Mousepad, 「安装 狐狸OS」)와 하단 패널(Start, 시계, Take over, System). 그린 Electron 가짜 데스크톱이 아닙니다.

## 스크린샷

![FoxOS 데스크톱: XFCE, 시작 메뉴, 하단 패널](docs/screenshots/os-0.3.4-desktop.png)

*FoxOS 데스크톱: XFCE, 시작 메뉴, 하단 패널*

![터미널의 foxos 명령](docs/screenshots/os-0.3.4-terminal.png)

*터미널의 foxos 명령*

![Thunar 파일 관리자](docs/screenshots/os-0.3.4-files.png)

*Thunar 파일 관리자*

![채팅과 도구 호출](docs/screenshots/bots-ui-chat-after.png)

*채팅과 도구 호출*

![승인 안내](docs/screenshots/bots-ui-approval-after.png)

*승인 안내*

![봇 설정](docs/screenshots/bots-ui-settings-after.png)

*봇 설정*

## 기능

- | 영역 | 내용 |
| --- | --- |
| 데스크톱 | 창 관리(끌기, 크기 조절, 최대화, 작업 표시줄), 시작 메뉴, 전역 검색(앱 + 작업 공간 파일), 세션 복원. 이모지 없음 |
| 프로그램 아이콘 | 각 프로그램은 자체 오픈 소스 프로젝트에 딸린 아이콘을 보여 줍니다. Everything 앱은 업스트림 `icon-128.png`(MIT 앱은 동봉, AGPL 앱은 설치 후 업스트림 구성 요소에서 읽음), LibreOffice는 이 컴퓨터 설치의 아이콘, 터미널은 시스템 터미널 아이콘, 편집기는 VS Code / Code - OSS 아이콘, 브라우저는 Electron 아이콘, ACP 에이전트는 등록표 `icon` 필드. 여우OS 자체의 프로그램(파일, 설정, 환경, 앱 센터)은 여우OS 스타일을 유지합니다. 선형 글꼴 아이콘은 단추 같은 컨트롤에만 씁니다. 출처와 허가는 [third-party-icons/NOTICE.md](apps/desktop/src/third-party-icons/NOTICE.md) |
| 내장 앱 | 터미널(node-pty / ConPTY), 파일 관리자, Monaco 편집기, 브라우저, 앱 센터, 설정, 설치 마법사, 환경 |
| 사무 | `foxos sheets` / `docs` / `slides`가 표준 .xlsx / .docx / .pptx를 읽고 씀(수식, 네이티브 차트, 표, 메모). LibreOffice는 네이티브 창에서 열고 계산과 내보내기를 함 |
| Everything 앱 | 오픈 소스 앱 51개(9개 그룹)를 이 컴퓨터에서 빌드해 실행. 각 앱에는 실제 인터페이스를 순회해 얻은 의미 명령(`foxos <앱> <자원> <동작>`)이 있습니다. [docs/everything-apps.md](docs/everything-apps.md)와 [docs/operations/](docs/operations/)를 보세요 |
| 에이전트 | ACP 클라이언트(세션 패널, 실행 위치: 호스트 또는 어떤 환경), ACP 공식 등록표에서 한 번에 설치, MCP 서비스(stdio / Streamable HTTP, 토큰, compact / full 도구 모음) |
| 보안과 협업 | 작업 공간 제약(`../` 거절, 심볼릭 링크 탈출, 예약 디렉터리), JSONL 감사 로그, 파일 잠금, 원자적 저장과 버전, 사람 인수(`PAUSED`, 종료 코드 8) |
| 환경 | Linux 네임스페이스 런타임(overlayfs, pivot_root, seccomp, cgroup v2 / rlimit), `.foxenv` 이미지, 스냅샷, 복제, 내보내기. Windows: WSL2, Windows Sandbox, Hyper-V. 제공자 프로토콜. **온라인 설치 프리셋 시스템**(데스크톱, 중국어, Node / Bun / Python, ACP 에이전트, foxos 브리지가 이미 갖춰진 Debian 12 / Ubuntu 24.04 / 여우OS, 그리고 Microsoft / Apple 공식 매체로 자동 구성하는 Windows 평가판과 macOS. 분할 볼륨 이어받기와 sha256 검증). [docs/presets.md](docs/presets.md)를 보세요 |
| 다국어 | 간체 중국어(기본)와 English. 설치 마법사 첫 단계와 설정에서 바꾸고, 바로 적용되며 저장됩니다. `foxos` 명령줄, MCP 도구 설명, 커널 오류 메시지는 `--lang` / `FOXOS_LANG`을 따릅니다(JSON 필드 이름과 오류 코드는 그대로). Windows 설치 프로그램과 `install.ps1`은 중·영 이중 언어. Everything 앱은 Chromium 언어로 여우OS 언어를 받으며, 업스트림이 중국어 인터페이스를 제공하는 것(spreadsheet)은 그에 맞춰 바뀌고, 나머지는 앱 센터에 '영어 인터페이스'로 표시합니다(앱별 기록은 [docs/everything-apps.md](docs/everything-apps.md)). 문구는 `apps/desktop/src/locales/`와 `packages/core/foxos/data/locales/`에 있습니다 |
| 스크롤 막대 | 시스템 기본 스크롤 막대를 쓰지 않습니다. 셸, 모든 창, Everything 앱(각 webview에 주입)이 여우OS의 가는 스크롤 막대를 공유합니다. 궤도는 투명하고, 평소에는 숨으며, 가리키거나 스크롤할 때 나타나고, 가리킬 때 넓어지며, 끌 때는 강조색이고, 밝고 어두운 테마를 따릅니다. Monaco와 터미널(xterm)은 같은 크기와 색을 씁니다 |

## 요구 사항

「환경」앱과 `foxos env` 명령이 격리 환경을 관리합니다. 자세한 내용은 [docs/environments.md](docs/environments.md):

- **Linux**: 자체 런타임. 비특권 사용자 네임스페이스 + overlayfs + pivot_root + seccomp. cgroup v2를 위임할 수 있으면 자원을 제한하고, 아니면 rlimit를 씁니다. 작업 공간은 `/workspace`에 마운트됩니다. 스냅샷, 복제, `.foxenv`로 내보내기가 되며, 에이전트는 환경 안에서 실행할 수 있습니다.
- **Windows**: WSL2 배포판(Ubuntu, Debian, Kali, openSUSE, Fedora, AlmaLinux, Rocky, Oracle Linux, Arch, Alpine…) 한 번에 설치. WSL을 자동 감지하고 켭니다. Windows Sandbox. Hyper-V 가상 머신.
- **macOS**: Virtualization.framework 백엔드(코드와 단위 테스트. 하드웨어에서는 검증되지 않음). macOS 게스트는 Apple 허가에 따라 비활성화됩니다.
- 제공자 프로토콜과 시스템 목록: [docs/environment-provider-protocol.md](docs/environment-provider-protocol.md). 참고 프로젝트와 라이선스 확인: [docs/virtualization-references.md](docs/virtualization-references.md).

가벼운 격리(`foxos sandbox`): 별도의 시스템을 만들지 않고 호스트의 도구를 바로 쓰지만, 읽고 쓸 수 있는 것은 작업 공간뿐이며 네트워크를 끌 수도 있습니다(Linux Landlock + seccomp, macOS Seatbelt, Windows 제한 토큰 / AppContainer + 작업 개체). 세션 패널의 '실행 위치'에서 '가벼운 샌드박스'를 고를 수 있습니다. 자세한 내용은 [docs/sandbox.md](docs/sandbox.md).

## 설치

> Linux / macOS: Ubuntu / Debian에서는 deb, Fedora / RHEL / openSUSE에서는 rpm, 그 외 또는 sudo 없이 ~/.local

```bash
git clone https://github.com/gatesenman/foxos.git && cd foxos
python3 -m venv .venv && .venv/bin/pip install -e 'packages/core[test]'
cd apps/desktop && npm ci && npm start
```

## 기여

이슈와 풀 리퀘스트를 환영합니다. 자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요. [SECURITY.md](SECURITY.md)가 있으면 그 안내에 따라 보안 문제를 비공개로 보고하고, 참여 시 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 지켜 주세요.

## 라이선스

이 저장소에는 LICENSE 파일이 없어 라이선스가 지정되지 않았습니다.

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

