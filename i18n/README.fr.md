<div align="center">

# rosettex

<p><a href="../README.md">English</a> · <a href="README.vi.md">Tiếng Việt</a> · <b>Français</b> · <a href="README.ru.md">Русский</a> · <a href="README.zh-Hans.md">简体中文</a> · <a href="README.zh-Hant.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ar.md">العربية</a> · <a href="README.fa.md">فارسی</a> · <a href="README.ur.md">اردو</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.bn.md">বাংলা</a> · <a href="README.gu.md">ગુજરાતી</a> · <a href="README.kn.md">ಕನ್ನಡ</a> · <a href="README.ta.md">தமிழ்</a> · <a href="README.te.md">తెలుగు</a> · <a href="README.th.md">ไทย</a> · <a href="README.my.md">မြန်မာ</a> · <a href="README.am.md">አማርኛ</a></p>

**Traduisez un article scientifique dans une autre langue et obtenez un PDF qui conserve la mise en page de l'original.**

[![PyPI](https://img.shields.io/github/v/tag/20235106-huynk/rosettex?style=flat-square&logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/rosettex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://pypi.org/project/rosettex/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE)

<img src="https://raw.githubusercontent.com/20235106-huynk/rosettex/main/assets/demo-pdf-fr.png" alt="Page 1 d'un article en anglais (à gauche) et la même page traduite en français par rosettex (à droite)" width="900">

<sub>À gauche : l'article original. À droite : la version française produite avec rosettex à partir de sa source TeX. Même mise en page, même figure, formules et citations conservées. Article : Liu et al., Swin Transformer, arXiv:2103.14030 (CC BY 4.0).</sub>

</div>

## Présentation

rosettex est un outil pour les agents de code IA (Claude Code, Codex, Copilot, Gemini CLI, Antigravity et d'autres). Vous donnez à votre agent un article — sous forme de sources TeX, d'identifiant arXiv, de DOI, de lien ou de PDF — et vous indiquez la langue souhaitée. L'agent se charge de la traduction ; rosettex gère tout le reste :

- il découpe l'article en petites feuilles numérotées et remplace formules, citations, références et liens par des marqueurs, afin que l'agent ne voie que le texte ;
- il indique à l'agent comment rédiger dans la langue cible : registre, ponctuation et espacement, traitement des termes techniques, des noms et des nombres, selon les guides de style publiés pour cette langue ;
- il vérifie chaque ligne traduite avant toute compilation : marqueurs conservés, nombres inchangés, termes du glossaire respectés, rien de laissé non traduit, rien de beaucoup plus long que l'original ;
- il génère le PDF selon la mise en page propre à l'article et indique précisément à l'agent quelles lignes raccourcir si le texte ne tient pas.

Les formules, citations et liens du résultat sont de vrais éléments, pas des images : vous pouvez les sélectionner, les copier et cliquer dessus.

## Deux modes d'entrée

| | Sources TeX | PDF |
|---|---|---|
| **Entrée** | un dossier, une archive, un identifiant ou lien arXiv, un DOI ou une URL de sources | un PDF contenant une couche texte (fichier `.pdf` local, DOI, URL directe de PDF ou article arXiv sans sources) |
| **Sortie** | l'article recompilé dans la langue cible, avec sa propre classe et ses paquets | les pages d'origine, avec le texte traduit écrit dans les mêmes cadres |
| **À utiliser quand** | les sources sont disponibles, et systématiquement lors d'un changement de sens d'écriture (de l'anglais vers l'arabe, par exemple) | il n'y a pas de sources |

rosettex choisit lui-même la voie à suivre : `rosettex fetch` accepte un article arXiv, un DOI ou une URL et utilise les sources TeX lorsqu'elles sont disponibles, en se rabattant sur le PDF sinon. Lorsqu'un DOI renvoie vers un PDF, `fetch` vérifie aussi Europe PMC pour obtenir le texte intégral de l'article afin que `prepare` découpe plus proprement les paragraphes, les titres et les formules en ligne. Sur la voie PDF, `rosettex prepare --pages 1-3,7` ne traduit que ces pages et laisse le reste dans la langue d'origine.

## Démarrage rapide

Envoyez ceci à votre agent de code :

```text
Install rosettex (https://github.com/20235106-huynk/rosettex) and connect it to yourself: install uv if it is
missing, then `uv tool install rosettex`, `rosettex setup` (follow its next_argv; it reuses the TeX already on this
machine and downloads only what is missing), `rosettex doctor`, and the rosettex plugin for your harness from the README
(if it is a `/plugin` or `/extensions` slash command, tell me to run it, or fall back to `rosettex install-skill`).
Do not install TeX yourself. No sudo; ask me before any download or installer.
```

Tout est installé dans votre dossier personnel, et l'agent vous demande votre accord avant tout téléchargement. Demandez-lui ensuite un article, par exemple : *« Traduis arXiv 1512.03385 en chinois simplifié et enregistre-le sous ~/papers/resnet.zh.pdf. »*

L'agent récupère l'article, prépare un glossaire pour le domaine, traduit feuille par feuille, corrige ce que `check` signale, génère le PDF, raccourcit les lignes demandées par `build`, puis vous indique où se trouve le fichier.

## Fonctionnement

```mermaid
flowchart LR
    A[TeX source<br/>or PDF] --> B[rosettex prepare<br/>sheets + placeholders]
    B --> C[Your agent<br/>translates]
    C --> D[rosettex check<br/>placeholders · numbers · terms]
    D --> E[rosettex build]
    E -->|text too long| C
    E --> F[Translated PDF]
```

Les mêmes étapes à la main :

```bash
rosettex fetch 2108.07760 -o work         # a folder, archive, arXiv ID or link, DOI, URL, or a local .pdf
rosettex prepare work --lang vi           # sheets in work/read/, glossary in work/terms.md
# ... write "sNNNN <translation>" lines into work/out/NN.txt ...
rosettex check work                       # repeat until it passes
rosettex build work --out paper.vi.pdf    # may ask for shorter lines; fix them and build again
```

Chaque commande accepte `--json` et indique à l'agent la commande suivante à exécuter, ce qui permet d'interrompre et de reprendre une traduction à tout moment.

## Connecter votre agent

La racine du dépôt est un plugin : une skill et un serveur MCP. Le serveur MCP est lancé avec `uvx` à partir de la version publiée sur PyPI ; [uv](https://docs.astral.sh/uv/) doit donc se trouver dans votre PATH. La première fois qu'il a besoin de TeX, rosettex le configure (voir [TeX](#tex) ci-dessous).

### Installer comme plugin

| Environnement | Commande |
|---|---|
| **Claude Code** | `/plugin marketplace add 20235106-huynk/rosettex`, puis `/plugin install rosettex@rosettex` |
| **Claude Desktop / claude.ai** | Customize › Plugins › Add marketplace `20235106-huynk/rosettex` |
| **Codex CLI / ChatGPT desktop** | `codex plugin marketplace add 20235106-huynk/rosettex`, puis installer `rosettex` depuis `/plugins` (ou le répertoire Plugins de l'application) |
| **GitHub Copilot CLI** | `copilot plugin install 20235106-huynk/rosettex` |
| **VS Code (Copilot)** | *Chat: Install Plugin from Source* avec l'URL du dépôt, ou ajouter `20235106-huynk/rosettex` à `chat.plugins.marketplaces` |
| **Antigravity** | `agy plugin install https://github.com/20235106-huynk/rosettex` |
| **Gemini CLI** | `gemini extensions install https://github.com/20235106-huynk/rosettex` |
| **Hermes** | `hermes plugins install 20235106-huynk/rosettex/plugins/hermes`, puis `hermes plugins enable rosettex` |
| **Devin** (Desktop, CLI, cloud) | `devin plugins install 20235106-huynk/rosettex` ; cloud : Customize › Add plugin › From repository |
| **Factory Droid** | `droid plugin marketplace add 20235106-huynk/rosettex`, puis `droid plugin install rosettex@rosettex` |
| **Auggie** | `auggie plugin marketplace add 20235106-huynk/rosettex`, puis activer `rosettex` dans `/plugins` |
| **Junie CLI** | `/extensions marketplace add 20235106-huynk/rosettex`, puis `/extensions install rosettex` |
| **Qwen Code** | `qwen extensions install https://github.com/20235106-huynk/rosettex` |
| **goose** | `goose plugin install https://github.com/20235106-huynk/rosettex.git` (skill uniquement ; ajoutez aussi l'entrée `goose` dans `config.yaml` depuis *Environnements avec leur propre syntaxe MCP* ci-dessous) |
| **Kiro IDE** | Powers › Add Custom Power › Import power from a repository URL |

### Skill + serveur MCP (tout autre environnement)

1. Installez la skill : `rosettex install-skill` (écrit dans `~/.agents/skills`, `~/.claude/skills`, `~/.gemini/config/skills`, ainsi que dans les dossiers de skills de Cline, Kiro, Qoder, Trae et CodeBuddy lorsqu'ils existent), ou `npx skills add 20235106-huynk/rosettex`.
2. Ajoutez le serveur MCP. La plupart des environnements (Cursor, Cline, Kiro, Qoder, Kimi Code, Pi, CodeBuddy, Warp, Junie, Auggie, Tabnine, Trae, JetBrains AI Assistant) acceptent le bloc standard dans leurs paramètres MCP :

```json
{ "mcpServers": { "rosettex": { "command": "uvx", "args": ["rosettex", "mcp"] } } }
```

<details>
<summary><b>Environnements avec leur propre syntaxe MCP</b></summary>

| Environnement | Emplacement | Entrée |
|---|---|---|
| OpenCode | `opencode.json` | `"mcp": { "servers": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } } }` |
| Kilo | `kilo.jsonc` | `"mcp": { "rosettex": { "type": "local", "command": ["uvx", "rosettex", "mcp"] } }` |
| Crush | `crush.json` | `"mcp": { "rosettex": { "type": "stdio", "command": "uvx", "args": ["rosettex", "mcp"] } }` |
| goose | `config.yaml` | `extensions: { rosettex: { name: rosettex, type: stdio, enabled: true, cmd: uvx, args: [rosettex, mcp], envs: {}, timeout: 300 } }` |
| Mistral Vibe | `config.toml` | `[[mcp_servers]]` avec `name = "rosettex"`, `transport = "stdio"`, `command = "uvx"`, `args = [...]` |
| Amp | CLI | `amp mcp add rosettex -- uvx rosettex mcp` |
| Zed | `settings.json` | `"context_servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| Zencoder | VS Code `settings.json` | `"zencoder.mcpServers"` avec le bloc standard |
| Visual Studio | `%USERPROFILE%\.mcp.json` | `"servers": { "rosettex": { "command": "uvx", "args": [...] } }` |
| GitHub Copilot cloud agent | Paramètres du dépôt › Copilot › MCP servers | `"type": "local"`, `"tools": ["*"]`, et installer uv dans `copilot-setup-steps.yml` |

Les environnements qui n'acceptent que les serveurs MCP distants (Android Studio, Replit, ChatGPT custom MCP) ne peuvent pas exécuter ce serveur stdio ; utilisez la skill et la CLI dans ce cas. Sans aucune intégration, dites simplement à l'agent : *« Exécute `rosettex guide` et suis-le. »*
</details>

## Installation manuelle

```bash
uv tool install rosettex
rosettex setup          # reuse the TeX you have and add what is missing, or install a small private TeX (asks first)
rosettex doctor         # check that everything works
rosettex install-skill  # copy the skill to your agents
```

Vous avez besoin de Python 3.11 ou plus récent et de [uv](https://docs.astral.sh/uv/). rosettex fonctionne sous Linux, macOS et Windows.

### TeX

rosettex nécessite une installation LaTeX, et `rosettex setup` s'en occupe :

- si vous avez déjà TeX Live ou TinyTeX (même s'il n'est pas dans votre PATH), rosettex le réutilise et télécharge uniquement les paquets manquants dans `~/.rosettex`. Votre installation TeX existante n'est jamais modifiée ;
- s'il n'y a pas de TeX utilisable, il propose d'installer un petit TinyTeX privé dans `~/.rosettex` (environ 105 Mo à télécharger) et attend votre réponse ;
- les paquets nécessaires à un article ou une langue donnés sont installés automatiquement la première fois que `build` en a besoin.

Pas de sudo, pas de paquets système.

### Paramètres

- `ROSETTEX_HOME` : emplacement où rosettex conserve son TeX et son état (`~/.rosettex` par défaut).
- `ROSETTEX_TEXBIN` : un dossier `bin` TeX à utiliser à la place de celui que rosettex trouverait automatiquement.

### Mise à jour et désinstallation

```bash
uv tool upgrade rosettex && rosettex install-skill --force
rosettex install-skill --remove && uv tool uninstall rosettex   # then delete ~/.rosettex
```

Si vous avez installé un plugin ou ajouté une entrée MCP à votre agent, supprimez-les également.

## Langues

Des données linguistiques existent pour environ 50 langues cibles (`src/rosettex/data/langs/`). Les langues suivantes ont été traduites de bout en bout :

| Écriture | Langues |
|---|---|
| Latine | Vietnamien, Français |
| Cyrillique | Russe |
| Han, Kana, Hangul | Chinois (simplifié et traditionnel), Japonais, Coréen |
| Arabe (de droite à gauche) | Arabe, Persan, Ourdou |
| Indienne | Hindi, Bengali, Gujarati, Kannada, Tamoul, Télougou |
| Asie du Sud-Est | Thaï, Birman |
| Éthiopienne | Amharique |

Chacune de ces langues dispose de ses propres règles de style pour la rédaction scientifique (dans son fichier sous `src/rosettex/data/langs/`). Les polices pour ces écritures (Noto et Vazirmatn) sont fournies avec rosettex, et le PDF produit permet de rechercher et de copier le texte dans la langue cible.

## Limites

- La voie PDF exige un PDF doté d'une véritable couche texte. Les articles numérisés (qui nécessiteraient de l'OCR) ne sont pas pris en charge.
- La voie PDF conserve le sens d'écriture de l'original : elle ne peut donc pas transformer un article écrit de gauche à droite en un document de droite à gauche. Utilisez les sources TeX pour cela.
- Sur la voie PDF, le texte à l'intérieur des tableaux reste dans la langue d'origine.
- L'écriture verticale et les formulaires PDF ne sont pas pris en charge.
- Les mises en page très serrées peuvent exiger des traductions plus courtes, que `build` demandera explicitement.
- `prepare --pages` ne fonctionne que sur la voie PDF (la voie TeX traduit toujours l'intégralité de l'article).
- Les articles protégés par un paywall, une connexion ou un contrôle anti-bot ne sont pas téléchargés ; votre agent tentera de trouver une copie en accès libre, ou vous pouvez télécharger l'article vous-même et indiquer le chemin local.

## Confidentialité

rosettex s'exécute sur votre ordinateur. Il n'y a ni serveur, ni compte, ni télémétrie. Il n'accède au réseau que pour télécharger ce que vous demandez : un article depuis arxiv.org, les métadonnées DOI depuis api.openalex.org et api.crossref.org, le texte intégral en accès libre depuis www.ebi.ac.uk (Europe PMC, voie PDF uniquement), le fichier depuis l'éditeur ou l'hôte de l'URL que vous avez fourni, des paquets TeX depuis github.com et mirror.ctan.org (uniquement après votre accord), et le paquet rosettex depuis PyPI lorsque `uvx` démarre le serveur MCP. Les articles locaux ne sont jamais envoyés ailleurs.

La traduction elle-même est effectuée par votre agent IA ; le texte qu'il envoie à son fournisseur de modèle est donc soumis aux conditions de ce fournisseur. Plus d'informations dans [PRIVACY.md](https://github.com/20235106-huynk/rosettex/blob/main/PRIVACY.md).

## Licence

MIT, voir [LICENSE](https://github.com/20235106-huynk/rosettex/blob/main/LICENSE). Les polices fournies sont sous licence SIL Open Font License 1.1 (`src/rosettex/data/fonts/LICENSES/`). Les changements entre versions figurent dans [CHANGELOG.md](https://github.com/20235106-huynk/rosettex/blob/main/CHANGELOG.md).
