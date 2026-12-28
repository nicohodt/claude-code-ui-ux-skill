# Claude Code UI/UX Skill: guía de inicio en español

Esta skill de código abierto ayuda a los asistentes de programación con IA a convertir una idea de producto en una interfaz y un sistema de diseño coherentes. En lugar de que el modelo repita siempre los mismos colores y componentes, propone decisiones adecuadas al tipo de producto a partir de una base de datos local.

La base de datos contiene **84 estilos de interfaz, 195 paletas de color, 82 combinaciones tipográficas, 105 pautas de UX, 164 reglas por sector y 25 tipos de gráficos**. Admite **29 tecnologías**. La búsqueda funciona en local y no necesita claves de API.

> Esta es una traducción parcial que cubre la instalación y los primeros pasos. Las tablas completas, más ejemplos y la solución de problemas están en el [README en inglés](README.md). Las correcciones de hablantes nativos son bienvenidas.

Este proyecto se basa en [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) de Next Level Builder. El paquete `ui-ux-pro-max-cli` de npm pertenece al proyecto original. Para instalar esta versión, usa el catálogo de plugins o `npx skills add nicohodt/claude-code-ui-ux-skill --skill ui-ux-pro-max`.

## Inicio rápido

### Instalar desde el catálogo de plugins de Claude Code

En una sesión de Claude Code:

```text
/plugin marketplace add nicohodt/claude-code-ui-ux-skill
/plugin install ui-ux-pro-max@claude-code-ui-ux-skill
```

### Instalar con la línea de comandos

El instalador necesita Node.js 22.12 o posterior, y los scripts de búsqueda usan Python 3 sin dependencias adicionales. Comprueba ambos con `node --version` y `python3 --version`. La skill no instala software por ti.

Instala la CLI y elige tu asistente en la carpeta del proyecto:

```bash
npm install -g ui-ux-pro-max-cli
cd /ruta/del/proyecto
uipro init --ai claude
```

Otros asistentes:

```bash
uipro init --ai cursor
uipro init --ai windsurf
uipro init --ai copilot
uipro init --ai codex
uipro init --ai gemini
uipro init --ai opencode
```

Usa `uipro init --ai all` para configurar todos los asistentes compatibles. Para tener la skill en todos tus proyectos:

```bash
uipro init --ai claude --global
```

## Tu primera petición

Después de instalarla, escribe por ejemplo: «Diseña una página de inicio para mi SaaS B2B. Debe poder usarse con teclado y leerse bien en el móvil». La skill se activa sola con peticiones de interfaz, sin comandos adicionales.

Las recomendaciones mejoran si indicas el público y el tipo de producto. Antes de publicar, revisa el indicador de foco, el contraste del texto y la preferencia de movimiento reducido.

## Actualizar y desinstalar

- `uipro versions`: muestra las versiones disponibles.
- `uipro update`: actualiza los archivos de la skill.
- `uipro uninstall`: elimina la instalación del proyecto. Añade `--global` para la instalación global.

Más información: [asistentes compatibles](README.md#supported-ai-assistants), [ejemplos de uso](README.md#usage--example-prompts), [solución de problemas](README.md#troubleshooting) y [guía de contribución](CONTRIBUTING.md).
