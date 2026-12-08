# FoxOS

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Plataforma de sistema operativo de escritorio para equipos de agentes de IA

**Última versión:** [v0.3.5-windows-preview](https://github.com/gatesenman/foxos/releases/tag/v0.3.5-windows-preview) (prelanzamiento)

<h1 align="center">FoxOS (狐狸OS)</h1>

Un sistema operativo de escritorio para agentes: aplicaciones de escritorio reales, una sola línea de comandos foxos y un conjunto de herramientas MCP para todo, registro de auditoría y toma de control humana, y una capa de aislamiento propia.

中文  ·  ISO arrancable  ·  Vista previa del compañero de Windows  ·  Guía de prueba de ISO  ·  AGENTS.md

Esta captura es del ISO de FoxOS 0.3.4 arrancado en QEMU (sesión en vivo, `zh_CN`, 1920×1080), con los diálogos del primer inicio de sesión cerrados. Muestra el escritorio xfwm4 real: el menú Whisker «开始» (favoritos: terminal, Thunar, Google Chrome, Mousepad, «安装 狐狸OS») y el panel inferior (Start, reloj, Take over, System), no un escritorio Electron pintado y falso.

## Capturas de pantalla

![Escritorio FoxOS: XFCE, menú Inicio y panel inferior](docs/screenshots/os-0.3.4-desktop.png)

*Escritorio FoxOS: XFCE, menú Inicio y panel inferior*

![Comandos foxos en un terminal](docs/screenshots/os-0.3.4-terminal.png)

*Comandos foxos en un terminal*

![Administrador de archivos Thunar](docs/screenshots/os-0.3.4-files.png)

*Administrador de archivos Thunar*

![Chat y llamadas a herramientas](docs/screenshots/bots-ui-chat-after.png)

*Chat y llamadas a herramientas*

![Indicación de aprobación](docs/screenshots/bots-ui-approval-after.png)

*Indicación de aprobación*

![Ajustes del bot](docs/screenshots/bots-ui-settings-after.png)

*Ajustes del bot*

## Funciones

- | Área | Contenido |
| --- | --- |
| Escritorio | Gestión de ventanas (arrastrar, redimensionar, maximizar, barra de tareas), menú Inicio, búsqueda global (aplicaciones + archivos del espacio de trabajo), restauración de sesión; sin emoji |
| Iconos de programas | Cada programa muestra el icono que trae su propio proyecto de código abierto: las aplicaciones Everything usan el `icon-128.png` de origen (incluido con las aplicaciones MIT; en las AGPL se lee del componente de origen tras instalar), LibreOffice usa el icono de la instalación local, el terminal usa el icono del terminal del sistema, el editor usa el de VS Code / Code - OSS, el navegador el de Electron y los agentes ACP el campo `icon` del registro. Los programas propios de FoxOS (Archivos, Ajustes, Entornos, Centro de aplicaciones) conservan el estilo FoxOS. Los iconos tipográficos lineales solo se usan en controles como botones. Fuentes y licencias en [third-party-icons/NOTICE.md](apps/desktop/src/third-party-icons/NOTICE.md) |
| Aplicaciones integradas | Terminal (node-pty / ConPTY), administrador de archivos, editor Monaco, navegador, Centro de aplicaciones, Ajustes, asistente de instalación, Entornos |
| Oficina | `foxos sheets` / `docs` / `slides` leen y escriben .xlsx / .docx / .pptx estándar (fórmulas, gráficos nativos, tablas, notas). LibreOffice abre en una ventana nativa, evalúa y exporta |
| Aplicaciones Everything | 51 aplicaciones de código abierto (9 grupos), construidas y ejecutadas en este equipo. Cada una tiene comandos semánticos recorridos desde la interfaz real (`foxos <aplicación> <recurso> <acción>`); véase [docs/everything-apps.md](docs/everything-apps.md) y [docs/operations/](docs/operations/) |
| Agentes | Cliente ACP (panel de sesión, lugar de ejecución: el anfitrión o un entorno), instalación de un clic desde el registro oficial ACP, servicios MCP (stdio / Streamable HTTP, tokens, conjuntos de herramientas compact / full) |
| Seguridad y colaboración | Restricciones del espacio de trabajo (rechazo de `../`, escape por enlace simbólico, directorios reservados), registro de auditoría JSONL, bloqueos de archivo, guardado atómico y versiones, toma de control humana (`PAUSED`, código de salida 8) |
| Entornos | Tiempo de ejecución de espacios de nombres Linux (overlayfs, pivot_root, seccomp, cgroup v2 / rlimit), imágenes `.foxenv`, instantáneas, clones, exportación; en Windows: WSL2, Windows Sandbox, Hyper-V; un protocolo de proveedores; **sistemas predefinidos de instalación en línea** (Debian 12 / Ubuntu 24.04 / FoxOS ya preparados con escritorio, chino, Node / Bun / Python, agentes ACP y un puente foxos, más la evaluación de Windows y macOS configurados automáticamente a partir de medios oficiales de Microsoft / Apple, con reanudación por volúmenes partidos y comprobación sha256); véase [docs/presets.md](docs/presets.md) |
| Idiomas | Chino simplificado (predeterminado) e inglés: se cambia en el primer paso del asistente y en Ajustes; el cambio aplica de inmediato y se guarda. La CLI `foxos`, las descripciones de herramientas MCP y los mensajes de error del núcleo siguen `--lang` / `FOXOS_LANG` (los nombres de campo JSON y los códigos de error no cambian). El instalador de Windows y `install.ps1` son bilingües en chino e inglés. Las aplicaciones Everything reciben el idioma de FoxOS a través del idioma de Chromium; las de origen que traen interfaz en chino (spreadsheet) cambian con él, y el resto se etiquetan «interfaz en inglés» en el Centro de aplicaciones (notas por aplicación en [docs/everything-apps.md](docs/everything-apps.md)). Las cadenas están en `apps/desktop/src/locales/` y `packages/core/foxos/data/locales/` |
| Barras de desplazamiento | No se usa la barra predeterminada del sistema. El shell, todas las ventanas y las aplicaciones Everything (inyectadas en cada webview) comparten una barra fina de FoxOS: pista transparente, oculta en reposo, visible al apuntar o desplazar, más ancha al apuntar, color de acento al arrastrar, y sigue el tema claro u oscuro. Monaco y el terminal (xterm) usan el mismo tamaño y color |

## Requisitos

La aplicación Entornos y el comando `foxos env` gestionan entornos aislados. Véase [docs/environments.md](docs/environments.md):

- **Linux**: un tiempo de ejecución propio, con espacios de nombres de usuario sin privilegios + overlayfs + pivot_root + seccomp. Cuando se puede delegar cgroup v2 se limitan los recursos; si no, se usa rlimit. El espacio de trabajo se monta en `/workspace`. Hay instantáneas, clonación y exportación a `.foxenv`, y los agentes pueden ejecutarse dentro de un entorno.
- **Windows**: instalación de un clic de distribuciones WSL2 (Ubuntu, Debian, Kali, openSUSE, Fedora, AlmaLinux, Rocky, Oracle Linux, Arch, Alpine…), con detección y activación automáticas de WSL; Windows Sandbox; máquinas virtuales Hyper-V.
- **macOS**: un backend de Virtualization.framework (código y pruebas unitarias; no verificado en hardware). Los invitados macOS están desactivados según la licencia de Apple.
- Protocolo de proveedores y catálogo de sistemas: [docs/environment-provider-protocol.md](docs/environment-provider-protocol.md). Proyectos de referencia y comprobación de licencias: [docs/virtualization-references.md](docs/virtualization-references.md).

Aislamiento ligero (`foxos sandbox`): no se crea un sistema aparte. Se usan directamente las herramientas del anfitrión, pero solo pueden leer y escribir el espacio de trabajo, y la red se puede apagar de forma opcional (Linux Landlock + seccomp, macOS Seatbelt, token restringido de Windows / AppContainer + objeto de trabajo). En «ubicación de ejecución» del panel de sesión se puede elegir «entorno aislado ligero». Véase [docs/sandbox.md](docs/sandbox.md).

## Instalación

> Linux / macOS: deb en Ubuntu / Debian, rpm en Fedora / RHEL / openSUSE, ~/.local en otros sitios o sin sudo

```bash
git clone https://github.com/gatesenman/foxos.git && cd foxos
python3 -m venv .venv && .venv/bin/pip install -e 'packages/core[test]'
cd apps/desktop && npm ci && npm start
```

## Contribuir

Se aceptan incidencias y solicitudes de incorporación. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Si existe [SECURITY.md](SECURITY.md), informe los problemas de seguridad en privado según ese documento, y siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) al participar.

## Licencia

Este repositorio no incluye un archivo LICENSE, por lo que la licencia no está especificada.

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

