# Claude Code UI/UX Skill: guia inicial em português

Esta skill de código aberto ajuda assistentes de programação com IA a transformar uma ideia de produto em uma interface e um design system coerentes. Em vez de repetir sempre as mesmas cores e componentes, o modelo recebe sugestões adequadas ao tipo de produto a partir de um banco de dados local.

O banco de dados reúne **84 estilos de interface, 195 paletas de cores, 82 combinações de fontes, 105 diretrizes de UX, 164 regras por setor e 25 tipos de gráficos**. Há suporte para **29 tecnologias**. A busca funciona localmente e não exige chave de API.

> Esta é uma tradução parcial que cobre a instalação e os primeiros passos. As tabelas completas, outros exemplos e a solução de problemas estão no [README em inglês](README.md). Correções de falantes nativos são bem-vindas.

Este projeto é baseado no [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) da Next Level Builder. O pacote npm `ui-ux-pro-max-cli` pertence ao projeto original. Para instalar esta versão, use o catálogo de plugins ou `npx skills add nicohodt/claude-code-ui-ux-skill --skill ui-ux-pro-max`.

## Início rápido

### Instalar pelo catálogo de plugins do Claude Code

Em uma sessão do Claude Code:

```text
/plugin marketplace add nicohodt/claude-code-ui-ux-skill
/plugin install ui-ux-pro-max@claude-code-ui-ux-skill
```

### Instalar pela linha de comando

O instalador exige Node.js 22.12 ou mais recente, e os scripts de busca usam Python 3 sem outras dependências. Verifique os dois com `node --version` e `python3 --version`. A skill não instala programas por você.

Instale a CLI e escolha seu assistente na pasta do projeto:

```bash
npm install -g ui-ux-pro-max-cli
cd /caminho/do/projeto
uipro init --ai claude
```

Outros assistentes:

```bash
uipro init --ai cursor
uipro init --ai windsurf
uipro init --ai copilot
uipro init --ai codex
uipro init --ai gemini
uipro init --ai opencode
```

Use `uipro init --ai all` para configurar todos os assistentes compatíveis. Para usar a skill em todos os seus projetos:

```bash
uipro init --ai claude --global
```

## Seu primeiro pedido

Depois de instalar, escreva por exemplo: “Crie uma landing page para o meu SaaS B2B. Ela precisa funcionar pelo teclado e ser fácil de ler no celular.” A skill é ativada automaticamente em pedidos de interface, sem comando extra.

Informe o público e o tipo de produto para receber sugestões melhores. Antes de publicar, confira o indicador de foco, o contraste do texto e a preferência por movimento reduzido.

## Atualizar e desinstalar

- `uipro versions`: mostra as versões disponíveis.
- `uipro update`: atualiza os arquivos da skill.
- `uipro uninstall`: remove a instalação do projeto. Acrescente `--global` para a instalação global.

Saiba mais: [assistentes compatíveis](README.md#supported-ai-assistants), [exemplos de uso](README.md#usage--example-prompts), [solução de problemas](README.md#troubleshooting) e [guia de contribuição](CONTRIBUTING.md).
