# Claude Code UI/UX Skill : guide de démarrage en français

Cette skill open source aide les assistants de programmation IA à transformer une idée de produit en une interface et un système de design cohérents. Au lieu de laisser le modèle reprendre toujours les mêmes couleurs et composants, elle propose des choix adaptés au type de produit à partir d'une base de données locale.

La base contient **84 styles d'interface, 195 palettes de couleurs, 82 associations de polices, 105 recommandations UX, 164 règles par secteur et 25 types de graphiques**. Elle prend en charge **29 technologies**. La recherche fonctionne en local, sans clé d'API.

> Cette traduction partielle couvre l'installation et les premiers pas. Les tableaux complets, d'autres exemples et le dépannage se trouvent dans le [README en anglais](README.md). Les corrections de locuteurs natifs sont les bienvenues.

Ce projet est basé sur [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) de Next Level Builder. Le paquet npm `ui-ux-pro-max-cli` appartient au projet d'origine. Pour installer cette version, utilisez le catalogue de plugins ou `npx skills add nicohodt/claude-code-ui-ux-skill --skill ui-ux-pro-max`.

## Démarrage rapide

### Installer depuis le catalogue de plugins de Claude Code

Dans une session Claude Code :

```text
/plugin marketplace add nicohodt/claude-code-ui-ux-skill
/plugin install ui-ux-pro-max@claude-code-ui-ux-skill
```

### Installer en ligne de commande

L'installateur nécessite Node.js 22.12 ou une version ultérieure, et les scripts de recherche utilisent Python 3 sans dépendance supplémentaire. Vérifiez les deux avec `node --version` et `python3 --version`. La skill n'installe aucun logiciel à votre place.

Installez la CLI, puis choisissez votre assistant dans le dossier du projet :

```bash
npm install -g ui-ux-pro-max-cli
cd /chemin/du/projet
uipro init --ai claude
```

Autres assistants :

```bash
uipro init --ai cursor
uipro init --ai windsurf
uipro init --ai copilot
uipro init --ai codex
uipro init --ai gemini
uipro init --ai opencode
```

Utilisez `uipro init --ai all` pour configurer tous les assistants pris en charge. Pour activer la skill dans tous vos projets :

```bash
uipro init --ai claude --global
```

## Votre première demande

Après l'installation, écrivez par exemple : « Conçois une page d'accueil pour mon SaaS B2B. Elle doit être utilisable au clavier et lisible sur mobile. » La skill s'active d'elle-même pour les demandes d'interface, sans commande supplémentaire.

Précisez le public et le type de produit pour obtenir de meilleures recommandations. Avant de publier, vérifiez l'indicateur de focus, le contraste du texte et la préférence de réduction des animations.

## Mettre à jour et désinstaller

- `uipro versions`: affiche les versions disponibles.
- `uipro update`: met à jour les fichiers de la skill.
- `uipro uninstall`: supprime l'installation du projet. Ajoutez `--global` pour l'installation globale.

Pour en savoir plus : [assistants pris en charge](README.md#supported-ai-assistants), [exemples d'utilisation](README.md#usage--example-prompts), [dépannage](README.md#troubleshooting) et [guide de contribution](CONTRIBUTING.md).
