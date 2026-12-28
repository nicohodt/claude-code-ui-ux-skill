---
name: ui-ux-pro-max
description: "UI/UX design intelligence for web and mobile. Searchable local database with 84 styles, 195 color palettes, 82 font pairings, 195 product types, 105 UX guidelines, 105 icon entries, 16 GSAP motion presets, 25 chart types, 28 page compositions, 24 CSS effects and a design audit across 29 stacks (React, Next.js, Vue, Nuxt, Svelte, Astro, SwiftUI, React Native, Flutter, Tailwind, shadcn/ui, Jetpack Compose, Angular, Laravel, JavaFX, WPF, WinUI, Avalonia, Uno Platform, UWP, Solid, Qwik, Remix, Blazor, Ionic, Lit, Kotlin Multiplatform, Three.js, and HTML/CSS). Use when designing, building, or reviewing UI: pages, components, color schemes, typography, layout, accessibility, animation, or data visualization."
---

# UI/UX Pro Max

A searchable design database plus two tools: one proposes design directions, one checks finished code. Use it to make deliberate choices. The brief, the brand and the existing design system always win over the database.

Use it when a task changes how something looks, feels, moves or is used. Skip it for backend, infrastructure and other non-visual work.

## Rules that matter most

1. **Start from the subject.** Name one object, material, place or action that belongs to this product and nobody else. Let it decide the main image, the color or the layout.
2. **One bold idea per page.** Keep everything around it quiet. If two things compete, cut one.
3. **Let the layout explain.** Do not add labels, badges, captions or descriptions that repeat what is already clear.
4. **Never invent proof.** No made-up testimonials, logos, user counts or statistics. Mark sample content as sample.
5. **Write real copy.** Say who it is for, what it does and what happens next. If the headline fits another product, rewrite it.
6. **Motion needs a reason.** Animate to show a result or a relationship. No fade-up on every section.
7. **Accessible by default.** Text contrast 4.5:1, visible focus, labels on inputs, keyboard access, 44px touch targets, reduced motion respected, no sideways scroll at 360px.

## Workflow

Paths below are for Claude Code. In other tools, run the scripts from this skill's own `scripts` folder. If `python` is missing, try `python3`, then `py -3`.

### 1. Read the brief and the project

Find the product, the audience, the single main action and the stack. Detect the stack from `package.json`, `pubspec.yaml`, `Package.swift` or `composer.json`. If you cannot tell, ask or use `html-tailwind`. **If the project already has tokens or components, use them and skip step 2.**

### 2. Choose a direction (new pages and redesigns)

```bash
python "${CLAUDE_PLUGIN_ROOT}/.claude/skills/ui-ux-pro-max/scripts/search.py" "<product> <audience> <key words>" --directions
```

You get three different starting points with a layout, colors, type and one effect. Pick one or combine them, and write down in three lines:

- the direction and why it fits this brief
- the one memorable element, taken from the subject
- what you are leaving out

Then ask: would I make this same page for another company in the same business? If yes, change the part that is generic before you write code.

For a full token set, add the design system generator. Use it for tokens and details, not as a reason to drop your direction:

```bash
python "${CLAUDE_PLUGIN_ROOT}/.claude/skills/ui-ux-pro-max/scripts/search.py" "<query>" --design-system -p "Project Name" [--variance 1-10] [--motion 1-10] [--density 1-10]
```

Add `--persist --output-dir "<project-root>"` to save it to `design-system/<project-slug>/MASTER.md`. Read an existing MASTER.md first. It is not overwritten without `--force`. Page rules in `design-system/<project-slug>/pages/<page>.md` override it.

### 3. Look up what you need

```bash
python "${CLAUDE_PLUGIN_ROOT}/.claude/skills/ui-ux-pro-max/scripts/search.py" "<words>" --domain <domain>
python "${CLAUDE_PLUGIN_ROOT}/.claude/skills/ui-ux-pro-max/scripts/search.py" "<words>" --stack <stack>
```

| Need | Domain |
|---|---|
| Layout for a hero, pricing, app screen, form, article or footer | `composition` |
| Modern CSS with fallback, such as popovers, view transitions or grain | `effects` |
| Generic patterns and what to do instead | `tells` |
| Styles, palettes, font pairs, single fonts | `style`, `color`, `typography`, `google-fonts` |
| Accessibility, forms, navigation, touch | `ux`, `web` |
| Product patterns and page order | `product`, `landing` |
| Charts, icons, GSAP motion, React performance | `chart`, `icons`, `gsap`, `react` |

**Stacks:** `react`, `nextjs`, `vue`, `svelte`, `astro`, `nuxtjs`, `nuxt-ui`, `angular`, `laravel`, `swiftui`, `react-native`, `flutter`, `jetpack-compose`, `html-tailwind`, `shadcn`, `threejs`, `javafx`, `wpf`, `winui`, `avalonia`, `uno`, `uwp`, `solid`, `qwik`, `remix`, `blazor`, `ionic`, `lit`, `kotlin-multiplatform`.

If a search finds nothing, try other words once. If it is still empty, say that the choice is yours and not from the database.

### 4. Build

- Set tokens first: colors by role, a type scale, spacing, radius by size.
- Make the main element work before you add sections. Each section must answer a new question.
- Use the real states: loading, empty, error, long text, one item, many items.
- Design the phone layout on purpose. Do not only stack the desktop columns.

### 5. Check, look, fix

```bash
python "${CLAUDE_PLUGIN_ROOT}/.claude/skills/ui-ux-pro-max/scripts/audit.py" <changed files or folder>
```

Fix every error. For each generic default it lists, either change it or be able to say why this page needs it. Three or more on one page means the layout needs work, not only the details. A clean report does not prove the page is good.

If you can take screenshots, look at 1440px and 390px. Ask what the eye lands on first, whether it is the right thing, and what can be removed. Fix the weakest part, then stop.

## More detail, read only when needed

- `references/craft.md`: hierarchy, type, color, space, imagery and motion decisions
- `references/quick-reference.md`: all UX rules by category
- `references/pro-rules.md`: checklist for native and mobile apps. Read it before delivering app UI.
