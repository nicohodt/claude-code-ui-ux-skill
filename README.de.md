# Claude Code UI/UX Skill: Schnellstart auf Deutsch

Dieser Open-Source-Skill hilft KI-Programmierassistenten, aus einer Produktidee eine stimmige Oberfläche und ein Designsystem zu entwickeln. Statt immer dieselben Farben und Komponenten zu verwenden, erhält das Modell passende Vorschläge für die jeweilige Produktart aus einer lokalen Datenbank.

Die Datenbank enthält **84 UI-Stile, 195 Farbpaletten, 82 Schriftkombinationen, 105 UX-Richtlinien, 164 Branchenregeln und 25 Diagrammtypen**. Unterstützt werden **29 Technologien**. Die Suche läuft lokal und braucht keinen API-Schlüssel.

> Diese Teilübersetzung behandelt die Installation und die ersten Schritte. Vollständige Tabellen, weitere Beispiele und die Fehlerbehebung stehen im [englischen README](README.md). Korrekturen von Muttersprachlern sind willkommen.

Dieses Projekt basiert auf [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) von Next Level Builder. Das npm-Paket `ui-ux-pro-max-cli` gehört zum Originalprojekt. Diese Version installierst du über den Plugin-Katalog oder mit `npx skills add nicohodt/claude-code-ui-ux-skill --skill ui-ux-pro-max`.

## Schnellstart

### Über den Plugin-Katalog von Claude Code installieren

In einer Claude-Code-Sitzung:

```text
/plugin marketplace add nicohodt/claude-code-ui-ux-skill
/plugin install ui-ux-pro-max@claude-code-ui-ux-skill
```

### Über die Kommandozeile installieren

Das Installationsprogramm benötigt Node.js 22.12 oder neuer, die Suchskripte nutzen Python 3 ohne weitere Abhängigkeiten. Prüfe beides mit `node --version` und `python3 --version`. Der Skill installiert keine Software für dich.

Installiere die CLI und wähle im Projektordner deinen Assistenten:

```bash
npm install -g ui-ux-pro-max-cli
cd /pfad/zum/projekt
uipro init --ai claude
```

Weitere Assistenten:

```bash
uipro init --ai cursor
uipro init --ai windsurf
uipro init --ai copilot
uipro init --ai codex
uipro init --ai gemini
uipro init --ai opencode
```

Mit `uipro init --ai all` richtest du alle unterstützten Assistenten ein. So steht der Skill in allen Projekten bereit:

```bash
uipro init --ai claude --global
```

## Deine erste Anfrage

Schreibe nach der Installation zum Beispiel: „Entwirf eine Landingpage für mein B2B-SaaS. Sie soll per Tastatur bedienbar und auf dem Handy gut lesbar sein.“ Der Skill wird bei Anfragen zur Oberfläche automatisch aktiv, ein zusätzlicher Befehl ist nicht nötig.

Nenne Zielgruppe und Produktart, um passendere Vorschläge zu erhalten. Prüfe vor der Veröffentlichung Fokusanzeige, Textkontrast und die Einstellung für reduzierte Bewegung.

## Aktualisieren und deinstallieren

- `uipro versions`: zeigt verfügbare Versionen.
- `uipro update`: aktualisiert die Dateien des Skills.
- `uipro uninstall`: entfernt die Installation aus dem Projekt. Ergänze `--global` für die globale Installation.

Mehr dazu: [unterstützte Assistenten](README.md#supported-ai-assistants), [Anwendungsbeispiele](README.md#usage--example-prompts), [Fehlerbehebung](README.md#troubleshooting) und [Leitfaden für Beiträge](CONTRIBUTING.md).
