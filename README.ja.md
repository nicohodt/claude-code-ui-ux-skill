# Claude Code UI/UX Skill：日本語クイックスタート

このオープンソースのスキルは、AI コーディングアシスタントが製品のアイデアから一貫した画面とデザインシステムを作れるように支援します。いつも同じ配色や部品に偏らないよう、製品の種類に合ったデザインをローカルのデータベースから提案します。

データベースには **84 種類の UI スタイル、195 種類の配色、82 組のフォントの組み合わせ、105 件の UX ガイドライン、164 件の業種別ルール、25 種類のグラフ**が収録されています。**29 の技術スタック**に対応しています。検索はローカルで動作し、API キーは不要です。

> これはインストールと初回の使い方を扱う部分翻訳です。すべての表、その他の例、トラブルシューティングは[英語版 README](README.md) をご覧ください。日本語話者による修正を歓迎します。

このプロジェクトは Next Level Builder の [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) を基にしています。npm の `ui-ux-pro-max-cli` は元のプロジェクトのパッケージです。このバージョンはプラグインカタログまたは `npx skills add nicohodt/claude-code-ui-ux-skill --skill ui-ux-pro-max` でインストールしてください。

## クイックスタート

### Claude Code のプラグインカタログからインストール

Claude Code のセッションで実行します。

```text
/plugin marketplace add nicohodt/claude-code-ui-ux-skill
/plugin install ui-ux-pro-max@claude-code-ui-ux-skill
```

### コマンドラインからインストール

インストーラーには Node.js 22.12 以降が必要です。検索スクリプトは Python 3 の標準ライブラリだけで動作します。`node --version` と `python3 --version` で確認してください。スキルが代わりにソフトウェアをインストールすることはありません。

CLI をインストールし、プロジェクトのフォルダーでアシスタントを選びます。

```bash
npm install -g ui-ux-pro-max-cli
cd /path/to/project
uipro init --ai claude
```

その他のアシスタント：

```bash
uipro init --ai cursor
uipro init --ai windsurf
uipro init --ai copilot
uipro init --ai codex
uipro init --ai gemini
uipro init --ai opencode
```

対応するすべてのアシスタントを設定するには `uipro init --ai all` を使います。すべてのプロジェクトで使う場合は次のとおりです。

```bash
uipro init --ai claude --global
```

## 最初の依頼

インストール後、たとえば「B2B SaaS のランディングページをデザインしてください。キーボードで操作でき、スマートフォンでも読みやすくしてください」と入力します。UI に関する依頼ではスキルが自動的に有効になり、追加のコマンドは不要です。

対象ユーザーと製品の種類を伝えると、より適した提案が得られます。公開前に、フォーカス表示、文字のコントラスト、視差効果を減らす設定への対応を確認してください。

## 更新とアンインストール

- `uipro versions`: 利用できるバージョンを表示します。
- `uipro update`: スキルのファイルを更新します。
- `uipro uninstall`: プロジェクトから削除します。グローバルインストールには `--global` を付けます。

詳細：[対応アシスタント](README.md#supported-ai-assistants)、[使用例](README.md#usage--example-prompts)、[トラブルシューティング](README.md#troubleshooting)、[コントリビューションガイド](CONTRIBUTING.md)
