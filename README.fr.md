<p align="right"><a href="./README.md">English</a> | <b>Français</b></p>

<p align="center">
  <img src="logo.png" alt="LaTeX Forge Gallery" width="420">
</p>

<p align="center">
  <b>Plus de 80 templates LaTeX sélectionnés, avec aperçus, testés, installables en une commande.</b>
</p>

<p align="center">
  <a href="https://thmsgo18.github.io/latex-forge-gallery/"><img src="https://img.shields.io/badge/▶_parcourir_la_galerie-en_ligne-39ff14?style=for-the-badge" alt="Parcourir la galerie"></a>
  <img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fthmsgo18%2Flatex-forge-gallery%2Fmain%2Fgallery.json&query=%24.templates.length&label=templates&color=39ff14&style=for-the-badge" alt="Nombre de templates">
  <a href="https://github.com/thmsgo18/latex-forge"><img src="https://img.shields.io/badge/fonctionne_avec-latex--forge-blue?style=for-the-badge" alt="Fonctionne avec latex-forge"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT%20%26%20autres-green?style=for-the-badge" alt="Licence"></a>
</p>

---

<p align="center">
  <a href="https://thmsgo18.github.io/latex-forge-gallery/">
    <img src="previews/cv/awesome-cv.png" alt="awesome-cv" width="135">
    <img src="previews/thesis/clean-thesis.png" alt="clean-thesis" width="135">
    <img src="previews/presentation/beamer-metropolis.png" alt="beamer-metropolis" width="135">
    <img src="previews/article/arxiv-template.png" alt="arxiv-template" width="135">
    <img src="previews/poster/tikzposter.png" alt="tikzposter" width="135">
    <img src="previews/book/elegantbook.png" alt="elegantbook" width="135">
  </a>
  <br>
  <a href="https://thmsgo18.github.io/latex-forge-gallery/"><b>→ Parcourir tous les templates avec aperçus</b></a>
</p>

## C'est quoi ?

C'est le registre officiel de templates de l'écosystème [LaTeX Forge](https://github.com/thmsgo18/latex-forge). Chaque template est sélectionné, compile du premier coup, et suit la même structure (`main.tex` à la racine), donc chacun d'eux devient un projet prêt à écrire en quelques secondes.

| | |
|---|---|
| 🌐 [**Site de la galerie**](https://thmsgo18.github.io/latex-forge-gallery/) | Parcourir, filtrer et prévisualiser chaque template, et les [logos d'établissements](https://thmsgo18.github.io/latex-forge-gallery/#logos) |
| ⌨️ [**CLI latex-forge**](https://github.com/thmsgo18/latex-forge) | Installer des templates et créer des projets depuis le terminal |
| 🧩 [**Extension VS Code**](https://github.com/thmsgo18/latex-forge-vscode) | Parcourir cette galerie et installer des templates **sans aucun terminal** |

## LaTeX Forge en action

https://github.com/user-attachments/assets/24b4b492-e271-4a96-a629-db1df27909cb

[![Voir sur YouTube](https://img.shields.io/badge/YouTube-Voir_la_vid%C3%A9o-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/watch?v=mXMGWlw9qoc)

## Utiliser un template

**Depuis le terminal** : installez une fois, créez autant de projets que vous voulez :

<p align="center">
  <img src="docs/assets/demo-install.gif" alt="Installation d'un template de la galerie" width="900">
</p>

```bash
latex-forge template install https://github.com/thmsgo18/latex-forge-gallery/tree/main/templates/cv/awesome-cv
latex-forge create --name mon-cv --template awesome-cv
```

**Sans terminal** : installez l'[extension VS Code](https://marketplace.visualstudio.com/items?itemName=thmsgo18.latex-forge-vscode), ouvrez **LaTeX Forge: Browse Template Gallery**, et cliquez **Install & Create** sur n'importe quelle carte.

Gardez vos templates à jour avec `latex-forge template update`.

## Templates

### CV / Curriculum Vitae

| Nom | Description | Moteur |
|-----|-------------|--------|
| `awesome-cv` | CV élégant avec sections colorées et icônes FontAwesome | XeLaTeX |
| `deedy-resume` | CV deux colonnes avec une mise en page claire et professionnelle | XeLaTeX |
| `altacv` | CV avec barres de compétences TikZ et frise chronologique | LuaLaTeX |
| `moderncv` | CV hautement personnalisable avec plusieurs styles | pdfLaTeX |
| `hipster-cv` | CV avec barre latérale colorée | LuaLaTeX |
| `twenty-seconds-cv` | CV barre latérale conçu pour être parcouru en 20 secondes | pdfLaTeX |
| `developer-cv` | CV académique avec liste de publications BibTeX automatique | pdfLaTeX |
| `sidebar-cv` | CV moderne avec barre latérale stylisée | pdfLaTeX |
| `friggeri-cv` | CV A4 élégant avec barres de section colorées et publications | XeLaTeX |
| `resume-openfont` | CV minimaliste une page avec polices open source | pdfLaTeX |
| `billryan-resume` | CV bilingue anglais/chinois avec FontAwesome | XeLaTeX |
| `mcdowell-cv` | CV compatible ATS, style McDowell | XeLaTeX |
| `rover-resume` | CV compatible ATS avec style unique | pdfLaTeX |
| `classic-cv` | CV classique une colonne | pdfLaTeX |
| `two-column-cv` | CV deux colonnes avec photo et QR code | pdfLaTeX |
| `infographic-cv` | CV infographique avec barres de compétences visuelles | XeLaTeX |
| `minimalist-cv` | CV ultra-minimaliste une page | pdfLaTeX |
| `modern-cv` | CV moderne avec barre latérale colorée et barres de compétences | XeLaTeX |
| `rows-cv` | CV en lignes horizontales avec sections épurées | XeLaTeX |
| `sidebarleft-cv` | CV avec barre latérale gauche et contacts iconographiques | LuaLaTeX |
| `infographics2-cv` | Deuxième variante de CV infographique avec frise chronologique | LuaLaTeX |
| `cv-en` | CV moderne en anglais par thmsgo18 avec icônes FontAwesome, sections formation, expérience, projets et compétences | LuaLaTeX |
| `cv-fr` | CV moderne en français par thmsgo18 avec icônes FontAwesome | LuaLaTeX |

### Thèse / Mémoire

| Nom | Description | Moteur |
|-----|-------------|--------|
| `clean-thesis` | Style de thèse propre, simple et élégant | pdfLaTeX |
| `cambridge-thesis` | Template de thèse de doctorat pour l'Université de Cambridge | pdfLaTeX |
| `memoir-thesis` | Mémoire professionnel avec une typographie soignée | pdfLaTeX |
| `dissertate` | Templates pré-formatés pour Harvard, Princeton et NYU | XeLaTeX |
| `tufte-thesis` | Thèse style livre inspirée d'Edward Tufte | pdfLaTeX |
| `mimosis-thesis` | Thèse minimaliste avec une typographie élégante | pdfLaTeX |
| `oxford-thesis` | Template de thèse pour l'Université d'Oxford | pdfLaTeX |
| `tuda-thesis` | Thèse officielle TU Darmstadt | pdfLaTeX |

### Article / Communication scientifique

| Nom | Description | Moteur |
|-----|-------------|--------|
| `neurips-paper` | Template pour les grandes conférences académiques | pdfLaTeX |
| `ieee-article` | Article au format IEEE avec la classe IEEEtran | pdfLaTeX |
| `acm-article` | Article LNCS/Springer pour les conférences en informatique | pdfLaTeX |
| `cvpr-paper` | Template CVPR/ICCV, à jour pour 2026 | pdfLaTeX |
| `arxiv-template` | Template de preprint style arXiv | pdfLaTeX |
| `elsarticle` | Template d'article pour les journaux Elsevier CAS | pdfLaTeX |
| `springer-lncs` | Template Springer LNCS amélioré pour les conférences CS | pdfLaTeX |
| `elegantpaper` | Template élégant pour working papers et prépublications | pdfLaTeX |
| `research` | Article de recherche académique en deux colonnes par thmsgo18, avec related work, méthodologie et expériences | LuaLaTeX |

### Rapport

| Nom | Description | Moteur |
|-----|-------------|--------|
| `elegant-report` | Rapport propre et élégant avec support bibliographique | pdfLaTeX |
| `technical-report` | Rapport technique / papier de cours professionnel | pdfLaTeX |
| `internship-report` | Rapport de stage au format UTBM | LuaLaTeX |
| `project-report` | Rapport de projet académique avec pages de certification | pdfLaTeX |
| `math-notes` | Notes de cours minimalistes avec environnements de théorèmes | pdfLaTeX |
| `elegant-notes` | Template de prise de notes avec environnements de théorèmes | pdfLaTeX |
| `homework-template` | Template de devoirs universitaires avec environnements problème/solution | pdfLaTeX |
| `lab-report` | Template de compte rendu de TP en style article | pdfLaTeX |
| `essay-collection` | Recueil d'essais avec résumés individuels et bibliographie | pdfLaTeX |
| `project-report-en` | Rapport de projet universitaire en anglais par thmsgo18, avec requirements, architecture, tests et bibliographie (style ISO/IEEE) | LuaLaTeX |
| `project-report-fr` | Rapport de projet universitaire en français par thmsgo18, avec cahier des charges, architecture, tests et bibliographie (style AFNOR/ISO) | LuaLaTeX |

### Présentation Beamer

| Nom | Description | Moteur |
|-----|-------------|--------|
| `beamer-metropolis` | Thème Beamer moderne et minimaliste | XeLaTeX |
| `beamer-focus` | Thème Beamer minimaliste avec palette de couleurs sombres | LuaLaTeX |
| `beamer-elegant` | Slides Beamer élégantes avec support des figures | pdfLaTeX |
| `beamer-corporate` | Slides Beamer professionnelles avec couleurs configurables | pdfLaTeX |
| `beamer-simple` | Template Beamer simple centré sur le contenu | pdfLaTeX |
| `beamer-auriga` | Présentation Beamer au style moderne et soigné | LuaLaTeX |

### Lettre

| Nom | Description | Moteur |
|-----|-------------|--------|
| `cover-letter-modern` | Lettre de motivation moderne avec une typographie claire | LuaLaTeX |
| `formal-letter` | Lettre de motivation au format journal, présentation professionnelle | pdfLaTeX |
| `motivation-letter` | Lettre de motivation pour candidatures académiques et emploi | pdfLaTeX |
| `moderncv-letter` | Lettre de motivation utilisant la classe moderncv | pdfLaTeX |

### Poster académique

| Nom | Description | Moteur |
|-----|-------------|--------|
| `beamerposter-landscape` | Poster académique en format paysage avec Beamer | pdfLaTeX |
| `tikzposter` | Poster académique avec TikZposter | XeLaTeX |
| `academic-poster` | Poster de conférence académique au thème Gemini | pdfLaTeX |
| `gemini-poster` | Template beamerposter Gemini, design épuré et moderne | XeLaTeX |

### Livre

| Nom | Description | Moteur |
|-----|-------------|--------|
| `elegantbook` | Template de livre élégant avec un style de chapitres soigné | XeLaTeX |
| `legrand-orange-book` | Template de livre structuré avec chapitres codés par couleur | XeLaTeX |

### Cheatsheet

| Nom | Description | Moteur |
|-----|-------------|--------|
| `cheatsheet` | Template de cheatsheet multi-colonnes compact pour fiches de référence | pdfLaTeX |

### Divers

| Nom | Description | Moteur |
|-----|-------------|--------|
| `invoice-simple` | Facture simple une page avec la classe scrlttr2 | pdfLaTeX |
| `invoice-multipage` | Facture multi-pages avec tableau détaillé et totaux | pdfLaTeX |
| `timesheet` | Feuille de temps mensuelle avec suivi des heures journalières | pdfLaTeX |
| `poem` | Template élégant de composition poétique avec environnements de vers | XeLaTeX |

### Projet Informatique L3 (Université Paris Cité)

Suite de 8 templates pour les documents standard du Projet Informatique L3 à l'Université Paris Cité. Charte graphique UPC, entièrement en français, compilables avec pdfLaTeX.

| Nom | Description |
|-----|-------------|
| `upc-cahier-des-charges` | Cahier des charges |
| `upc-rapport-final` | Rapport final |
| `upc-conception-detaillee` | Conception détaillée |
| `upc-manuel-installation` | Manuel d'installation |
| `upc-manuel-utilisation` | Manuel d'utilisation |
| `upc-rapport-tests` | Rapport de tests |
| `upc-documentation-technique` | Documentation technique interne |
| `upc-cahier-recette` | Cahier de recette |

> **Personnalisation rapide :** modifier les commandes `\renewcommand` en haut de chaque `main.tex` (groupe, encadrant, auteurs, version, résumé).

## Logos d'établissements

Le dossier [`logos/`](logos/) est un catalogue de logos officiels d'universités et de leurs composantes (UFR, facultés, IUT…), en commençant par les universités de Paris et d'Île-de-France. Choisissez le vôtre une fois : chaque nouveau projet latex-forge reçoit ses logos dans `assets/logos/`, déjà placés sur la page de titre. Parcourez-les sur la [page Logos du site](https://thmsgo18.github.io/latex-forge-gallery/#logos) ou, dans VS Code, avec **LaTeX Forge: Browse Logo Gallery**.

```bash
latex-forge logo search "paris cite maths"
latex-forge logo use universite-paris-cite/ufr-mathematiques-informatique
```

Votre établissement manque ? [Ajoutez-le](CONTRIBUTING.md#adding-your-institutions-logos) (un dossier et un petit fichier TOML), ou [demandez-le](https://github.com/thmsgo18/latex-forge-gallery/issues/new?template=logo-request.yml).

## Compatibilité

Chaque template contient un `main.tex` à la racine de son répertoire, un `frontmatter/metadata.tex` avec des placeholders standards (pré-remplis par votre [profil latex-forge](https://github.com/thmsgo18/latex-forge/blob/main/README.fr.md#votre-profil)), et déclare son moteur dans `latexforge.toml` (ainsi que, une fois générée, la liste exacte des paquets TeX Live dont il a besoin, pour que latex-forge les installe d'avance sur un TinyTeX léger), ce qui le rend entièrement compatible avec `latex-forge create`.

## Contribuer un template

Vous souhaitez ajouter un template ? Consultez [CONTRIBUTING.md](CONTRIBUTING.md) : structure requise, placeholders standards, déclaration du moteur, format `gallery.json` et génération des previews. Lancez `python3 scripts/validate.py` avant d'ouvrir une PR.

Le GIF de démo se régénère avec [vhs](https://github.com/charmbracelet/vhs) : `./docs/demo/record.sh`.

## Sources et licences

Tous les templates sont issus de dépôts publics avec des licences permissives ; tout le crédit revient à leurs auteurs originaux, listés dans [SOURCES.md](SOURCES.md). La structure de la galerie, les scripts et les outils sont sous [licence MIT](LICENSE) ; chaque template conserve sa licence d'origine (MIT, Apache 2.0, LPPL, CC BY/BY-SA/BY-NC-SA). Les logos d'établissements sont des marques de leurs établissements, pas des fichiers sous licence MIT : voir [logos/NOTICE.md](logos/NOTICE.md).

## Projets liés

- [**latex-forge**](https://github.com/thmsgo18/latex-forge) : la CLI qui transforme ces templates en projets prêts à écrire
- [**latex-forge-vscode**](https://github.com/thmsgo18/latex-forge-vscode) : l'extension VS Code avec une galerie intégrée
- [**latex-forge-skill**](https://github.com/thmsgo18/latex-forge-skill) : un skill Claude qui choisit des templates dans cette galerie et pilote tout le workflow depuis une conversation

## Auteur

Réalisé par [thmsgo18](https://github.com/thmsgo18)
