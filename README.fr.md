# FoxOS

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Plateforme de système d'exploitation bureau pour les équipes d'agents IA

**Dernière version:** [v0.3.5-windows-preview](https://github.com/gatesenman/foxos/releases/tag/v0.3.5-windows-preview) (préversion)

<h1 align="center">FoxOS (狐狸OS)</h1>

Un système d'exploitation de bureau pour agents : de vraies applications de bureau, une seule ligne de commande foxos et un jeu d'outils MCP pour tout, journal d'audit et prise de contrôle humaine, et une couche d'isolation maison.

中文  ·  ISO amorçable  ·  Aperçu du compagnon Windows  ·  Guide de test ISO  ·  AGENTS.md

Cette capture vient de l'ISO FoxOS 0.3.4 démarré dans QEMU (session live, `zh_CN`, 1920×1080), avec les dialogues de première connexion fermés. Elle montre le vrai bureau xfwm4 : le menu Whisker « 开始 » (favoris : terminal, Thunar, Google Chrome, Mousepad, « 安装 狐狸OS ») et le panneau inférieur (Start, horloge, Take over, System), pas un faux bureau Electron peint.

## Captures d'écran

![Bureau FoxOS : XFCE, menu Démarrer et panneau inférieur](docs/screenshots/os-0.3.4-desktop.png)

*Bureau FoxOS : XFCE, menu Démarrer et panneau inférieur*

![Commandes foxos dans un terminal](docs/screenshots/os-0.3.4-terminal.png)

*Commandes foxos dans un terminal*

![Gestionnaire de fichiers Thunar](docs/screenshots/os-0.3.4-files.png)

*Gestionnaire de fichiers Thunar*

![Discussion et appels d'outils](docs/screenshots/bots-ui-chat-after.png)

*Discussion et appels d'outils*

![Invite d'approbation](docs/screenshots/bots-ui-approval-after.png)

*Invite d'approbation*

![Paramètres du robot](docs/screenshots/bots-ui-settings-after.png)

*Paramètres du robot*

## Fonctionnalités

- | Domaine | Contenu |
| --- | --- |
| Bureau | Gestion des fenêtres (glisser, redimensionner, agrandir, barre des tâches), menu Démarrer, recherche globale (applications + fichiers de l'espace de travail), restauration de session ; pas d'emoji |
| Icônes des programmes | Chaque programme affiche l'icône livrée avec son propre projet open source : les applications Everything utilisent le `icon-128.png` d'amont (inclus avec les applications MIT ; pour les applications AGPL, il est lu dans le composant d'amont après installation), LibreOffice utilise l'icône de l'installation locale, le terminal celle du terminal système, l'éditeur celle de VS Code / Code - OSS, le navigateur celle d'Electron, et les agents ACP le champ `icon` du registre. Les programmes propres à FoxOS (Fichiers, Paramètres, Environnements, Centre d'applications) conservent le style FoxOS. Les icônes typographiques linéaires ne servent que pour des commandes telles que les boutons. Sources et licences dans [third-party-icons/NOTICE.md](apps/desktop/src/third-party-icons/NOTICE.md) |
| Applications intégrées | Terminal (node-pty / ConPTY), gestionnaire de fichiers, éditeur Monaco, navigateur, Centre d'applications, Paramètres, assistant d'installation, Environnements |
| Bureautique | `foxos sheets` / `docs` / `slides` lisent et écrivent les .xlsx / .docx / .pptx standard (formules, graphiques natifs, tableaux, notes). LibreOffice s'ouvre dans une fenêtre native, évalue et exporte |
| Applications Everything | 51 applications open source (9 groupes), construites et exécutées sur cet ordinateur. Chaque application a des commandes sémantiques parcourues depuis l'interface réelle (`foxos <application> <ressource> <action>`) ; voir [docs/everything-apps.md](docs/everything-apps.md) et [docs/operations/](docs/operations/) |
| Agents | Client ACP (panneau de session, lieu d'exécution : l'hôte ou un environnement), installation en un clic depuis le registre officiel ACP, services MCP (stdio / Streamable HTTP, jetons, ensembles d'outils compact / full) |
| Sécurité et collaboration | Contraintes de l'espace de travail (refus de `../`, évasion par lien symbolique, répertoires réservés), journal d'audit JSONL, verrous de fichiers, enregistrement atomique et versions, prise de contrôle humaine (`PAUSED`, code de sortie 8) |
| Environnements | Runtime d'espaces de noms Linux (overlayfs, pivot_root, seccomp, cgroup v2 / rlimit), images `.foxenv`, instantanés, clones, export ; sous Windows : WSL2, Windows Sandbox, Hyper-V ; un protocole de fournisseurs ; **systèmes prédéfinis d'installation en ligne** (Debian 12 / Ubuntu 24.04 / FoxOS déjà préparés avec un bureau, le chinois, Node / Bun / Python, des agents ACP et un pont foxos, plus l'évaluation Windows et macOS configurés automatiquement à partir des supports officiels Microsoft / Apple, avec reprise par volumes fractionnés et contrôle sha256) ; voir [docs/presets.md](docs/presets.md) |
| Langues | Chinois simplifié (par défaut) et anglais : bascule à la première étape de l'assistant et dans Paramètres ; le changement prend effet immédiatement et est enregistré. La CLI `foxos`, les descriptions d'outils MCP et les messages d'erreur du noyau suivent `--lang` / `FOXOS_LANG` (les noms de champs JSON et les codes d'erreur restent inchangés). L'installeur Windows et `install.ps1` sont bilingues chinois-anglais. Les applications Everything reçoivent la langue FoxOS via la langue Chromium ; celles d'amont qui livrent une interface chinoise (spreadsheet) basculent avec elle, et les autres sont étiquetées « interface anglaise » dans le Centre d'applications (notes par application dans [docs/everything-apps.md](docs/everything-apps.md)). Les chaînes se trouvent dans `apps/desktop/src/locales/` et `packages/core/foxos/data/locales/` |
| Barres de défilement | La barre système par défaut n'est pas utilisée. Le shell, toutes les fenêtres et les applications Everything (injectées dans chaque webview) partagent une barre fine FoxOS : piste transparente, cachée au repos, visible au survol ou au défilement, plus large au survol, couleur d'accentuation pendant le glisser, et elle suit le thème clair ou sombre. Monaco et le terminal (xterm) utilisent la même taille et les mêmes couleurs |

## Prérequis

L'application Environnements et la commande `foxos env` gèrent des environnements isolés. Voir [docs/environments.md](docs/environments.md) :

- **Linux** : un runtime maison, avec des espaces de noms utilisateur non privilégiés + overlayfs + pivot_root + seccomp. Lorsque cgroup v2 peut être délégué, les ressources sont limitées ; sinon rlimit est utilisé. L'espace de travail est monté sur `/workspace`. Instantané, clonage et export vers `.foxenv` sont pris en charge, et les agents peuvent s'exécuter dans un environnement.
- **Windows** : installation en un clic de distributions WSL2 (Ubuntu, Debian, Kali, openSUSE, Fedora, AlmaLinux, Rocky, Oracle Linux, Arch, Alpine…), avec détection et activation automatiques de WSL ; Windows Sandbox ; machines virtuelles Hyper-V.
- **macOS** : un backend Virtualization.framework (code et tests unitaires ; non vérifié sur le matériel). Les invités macOS sont désactivés selon la licence Apple.
- Protocole des fournisseurs et catalogue système : [docs/environment-provider-protocol.md](docs/environment-provider-protocol.md). Projets de référence et vérification des licences : [docs/virtualization-references.md](docs/virtualization-references.md).

Isolation légère (`foxos sandbox`) : aucun système séparé n'est créé. Les outils de l'hôte sont utilisés directement, mais ils ne peuvent lire et écrire que l'espace de travail, et le réseau peut éventuellement être coupé (Linux Landlock + seccomp, macOS Seatbelt, jeton restreint Windows / AppContainer + objet de travail). L'« emplacement d'exécution » du panneau de session peut être réglé sur « bac à sable léger ». Voir [docs/sandbox.md](docs/sandbox.md).

## Installation

> Linux / macOS : deb sur Ubuntu / Debian, rpm sur Fedora / RHEL / openSUSE, ~/.local ailleurs ou sans sudo

```bash
git clone https://github.com/gatesenman/foxos.git && cd foxos
python3 -m venv .venv && .venv/bin/pip install -e 'packages/core[test]'
cd apps/desktop && npm ci && npm start
```

## Contribution

Les issues et les pull requests sont les bienvenues. Voir [CONTRIBUTING.md](CONTRIBUTING.md). Si [SECURITY.md](SECURITY.md) existe, signalez les problèmes de sécurité en privé selon ce document, et respectez [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) lorsque vous participez.

## Licence

Ce dépôt n'inclut pas de fichier LICENSE ; la licence n'est donc pas spécifiée.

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

