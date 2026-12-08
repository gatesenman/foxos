# FoxOS

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md)

Plataforma de sistema operativo de ambiente de trabalho para equipas de agentes de IA

**Última versão:** [v0.3.5-windows-preview](https://github.com/gatesenman/foxos/releases/tag/v0.3.5-windows-preview) (pré-lançamento)

<h1 align="center">FoxOS (狐狸OS)</h1>

Um sistema operativo de ambiente de trabalho para agentes: aplicações de ambiente de trabalho reais, uma só linha de comandos foxos e um conjunto de ferramentas MCP para tudo, registo de auditoria e tomada de controlo humana, e uma camada de isolamento própria.

中文  ·  ISO arrancável  ·  Pré-visualização do companheiro Windows  ·  Guia de teste de ISO  ·  AGENTS.md

Esta captura é do ISO FoxOS 0.3.4 arrancado no QEMU (sessão ao vivo, `zh_CN`, 1920×1080), com os diálogos do primeiro início de sessão fechados. Mostra o ambiente de trabalho xfwm4 real: o menu Whisker «开始» (favoritos: terminal, Thunar, Google Chrome, Mousepad, «安装 狐狸OS») e o painel inferior (Start, relógio, Take over, System), não um ambiente de trabalho Electron pintado e falso.

## Capturas de ecrã

![Ambiente de trabalho FoxOS: XFCE, menu Iniciar e painel inferior](docs/screenshots/os-0.3.4-desktop.png)

*Ambiente de trabalho FoxOS: XFCE, menu Iniciar e painel inferior*

![Comandos foxos num terminal](docs/screenshots/os-0.3.4-terminal.png)

*Comandos foxos num terminal*

![Gestor de ficheiros Thunar](docs/screenshots/os-0.3.4-files.png)

*Gestor de ficheiros Thunar*

![Conversação e chamadas de ferramentas](docs/screenshots/bots-ui-chat-after.png)

*Conversação e chamadas de ferramentas*

![Pedido de aprovação](docs/screenshots/bots-ui-approval-after.png)

*Pedido de aprovação*

![Definições do bot](docs/screenshots/bots-ui-settings-after.png)

*Definições do bot*

## Funcionalidades

- | Área | Conteúdo |
| --- | --- |
| Ambiente de trabalho | Gestão de janelas (arrastar, redimensionar, maximizar, barra de tarefas), menu Iniciar, pesquisa global (aplicações + ficheiros do espaço de trabalho), restauro de sessão; sem emoji |
| Ícones de programas | Cada programa mostra o ícone que vem com o seu próprio projeto de código aberto: as aplicações Everything usam o `icon-128.png` de origem (incluído nas aplicações MIT; nas AGPL é lido do componente de origem após instalar), o LibreOffice usa o ícone da instalação local, o terminal o ícone do terminal do sistema, o editor o de VS Code / Code - OSS, o navegador o do Electron e os agentes ACP o campo `icon` do registo. Os programas próprios do FoxOS (Ficheiros, Definições, Ambientes, Centro de aplicações) conservam o estilo FoxOS. Os ícones tipográficos lineares só se usam em controlos como botões. Fontes e licenças em [third-party-icons/NOTICE.md](apps/desktop/src/third-party-icons/NOTICE.md) |
| Aplicações incluídas | Terminal (node-pty / ConPTY), gestor de ficheiros, editor Monaco, navegador, Centro de aplicações, Definições, assistente de instalação, Ambientes |
| Escritório | `foxos sheets` / `docs` / `slides` leem e escrevem .xlsx / .docx / .pptx padrão (fórmulas, gráficos nativos, tabelas, notas). O LibreOffice abre numa janela nativa, avalia e exporta |
| Aplicações Everything | 51 aplicações de código aberto (9 grupos), compiladas e executadas neste computador. Cada uma tem comandos semânticos percorridos a partir da interface real (`foxos <aplicação> <recurso> <ação>`); ver [docs/everything-apps.md](docs/everything-apps.md) e [docs/operations/](docs/operations/) |
| Agentes | Cliente ACP (painel de sessão, local de execução: o anfitrião ou um ambiente), instalação com um clique a partir do registo oficial ACP, serviços MCP (stdio / Streamable HTTP, tokens, conjuntos de ferramentas compact / full) |
| Segurança e colaboração | Restrições do espaço de trabalho (recusa de `../`, fuga por ligação simbólica, diretórios reservados), registo de auditoria JSONL, bloqueios de ficheiro, gravação atómica e versões, tomada de controlo humana (`PAUSED`, código de saída 8) |
| Ambientes | Runtime de espaços de nomes Linux (overlayfs, pivot_root, seccomp, cgroup v2 / rlimit), imagens `.foxenv`, instantâneos, clones, exportação; no Windows: WSL2, Windows Sandbox, Hyper-V; um protocolo de fornecedores; **sistemas predefinidos de instalação em linha** (Debian 12 / Ubuntu 24.04 / FoxOS já preparados com ambiente de trabalho, chinês, Node / Bun / Python, agentes ACP e uma ponte foxos, mais a avaliação do Windows e o macOS configurados automaticamente a partir de meios oficiais da Microsoft / Apple, com retoma por volumes partidos e verificação sha256); ver [docs/presets.md](docs/presets.md) |
| Idiomas | Chinês simplificado (predefinição) e inglês: muda-se no primeiro passo do assistente e nas Definições; a alteração aplica-se de imediato e é guardada. A CLI `foxos`, as descrições de ferramentas MCP e as mensagens de erro do núcleo seguem `--lang` / `FOXOS_LANG` (os nomes de campo JSON e os códigos de erro permanecem iguais). O instalador Windows e o `install.ps1` são bilingues em chinês e inglês. As aplicações Everything recebem o idioma FoxOS através do idioma Chromium; as de origem que trazem interface em chinês (spreadsheet) mudam com ele, e as restantes são etiquetadas «interface em inglês» no Centro de aplicações (notas por aplicação em [docs/everything-apps.md](docs/everything-apps.md)). As cadeias estão em `apps/desktop/src/locales/` e `packages/core/foxos/data/locales/` |
| Barras de deslocamento | Não se usa a barra predefinida do sistema. A casca, todas as janelas e as aplicações Everything (injetadas em cada webview) partilham uma barra fina FoxOS: pista transparente, oculta em repouso, visível ao apontar ou deslocar, mais larga ao apontar, cor de ênfase ao arrastar, e segue o tema claro ou escuro. O Monaco e o terminal (xterm) usam o mesmo tamanho e as mesmas cores |

## Requisitos

A aplicação Ambientes e o comando `foxos env` gerem ambientes isolados. Ver [docs/environments.md](docs/environments.md):

- **Linux**: um runtime próprio, com espaços de nomes de utilizador sem privilégios + overlayfs + pivot_root + seccomp. Quando o cgroup v2 pode ser delegado, os recursos são limitados; caso contrário usa-se rlimit. O espaço de trabalho é montado em `/workspace`. São suportados instantâneo, clonagem e exportação para `.foxenv`, e os agentes podem correr dentro de um ambiente.
- **Windows**: instalação com um clique de distribuições WSL2 (Ubuntu, Debian, Kali, openSUSE, Fedora, AlmaLinux, Rocky, Oracle Linux, Arch, Alpine…), com deteção e ativação automáticas do WSL; Windows Sandbox; máquinas virtuais Hyper-V.
- **macOS**: um backend Virtualization.framework (código e testes unitários; não verificado em hardware). Os convidados macOS estão desativados segundo a licença da Apple.
- Protocolo de fornecedores e catálogo de sistemas: [docs/environment-provider-protocol.md](docs/environment-provider-protocol.md). Projetos de referência e verificação de licenças: [docs/virtualization-references.md](docs/virtualization-references.md).

Isolamento ligeiro (`foxos sandbox`): não se cria um sistema à parte. Usam-se diretamente as ferramentas do anfitrião, mas só podem ler e escrever o espaço de trabalho, e a rede pode ser desligada de forma opcional (Linux Landlock + seccomp, macOS Seatbelt, token restrito do Windows / AppContainer + objeto de trabalho). A «localização de execução» do painel de sessão pode ser definida como «ambiente isolado ligeiro». Ver [docs/sandbox.md](docs/sandbox.md).

## Instalação

> Linux / macOS: deb no Ubuntu / Debian, rpm no Fedora / RHEL / openSUSE, ~/.local noutro lado ou sem sudo

```bash
git clone https://github.com/gatesenman/foxos.git && cd foxos
python3 -m venv .venv && .venv/bin/pip install -e 'packages/core[test]'
cd apps/desktop && npm ci && npm start
```

## Contribuir

Issues e pull requests são bem-vindos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Se existir [SECURITY.md](SECURITY.md), reporte problemas de segurança em privado conforme esse ficheiro, e siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ao participar.

## Licença

Este repositório não inclui um ficheiro LICENSE, pelo que a licença não está especificada.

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

