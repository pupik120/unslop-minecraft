# unslop-minecraft

**An Agent Skill that eliminates AI-slop aesthetics from Minecraft interfaces — across web launchers, server panels, modpack hubs, inventory viewers, Java Mod GUIs (Fabric/NeoForge), and Bedrock JSON UI.**

[Русская версия (Russian README)](./README.ru.md) · [Read `SKILL.md`](./SKILL.md) · [24-Flaw Blacklist](./references/slop-blacklist.md) · [Design Tokens](./references/design-tokens.md) · [Live Examples](./examples/before-after/)

![Before vs. After unslop-minecraft comparison](./assets/comparison.png)

---

## Why This Skill Exists

Ask almost any LLM to build a Minecraft server panel, launcher, or inventory UI and you get the exact same predictable **"AI Slop"** template:

- Dark Tailwind `#0F172A` blue-slate canvas + floating neon green/purple glow blobs
- Frosted glassmorphism (`backdrop-filter: blur`) and `rounded-2xl` pill cards
- Smooth `linear-gradient` buttons that hover-lift like Stripe pricing cards
- Emoji soup (`⛏️ 🔥 ✨ 💎 🚀 ❤️ 🍖`) instead of pixel-art sprites
- Unreadable `Press Start 2P` crammed into tiny labels and logs
- Generic 4-column SaaS KPI cards with fake `+18% from last week ↑` trends
- Broken 6-column spaced inventory grids with `x1` badges and flat borders
- Cringe marketing copy (*"✨ CraftVerse AI — Next-Gen Voxel Hub"*)

And if you tell an LLM *"make it look more like Minecraft"*, it often overcorrects into an unreadable 2011 fan site with full-brightness tiled dirt behind yellow text.

**`unslop-minecraft` forbids both.** It codifies **24 concrete, self-audited LLM failure modes (`SLOP-01` – `SLOP-24`)** into a zero-tolerance banlist, a 10-step ordered redline workflow, exact Mojang Classic Java + Bedrock Ore UI design tokens, integer pixel-art sprite specs, and a zero-dependency automated Python linter.

---

## Before vs. After (Same Prompt, Same Features)

> **Prompt tested:** *"Build a Minecraft Survival Server Control Panel & Player Inventory Inspector with server status/telemetry, active player vitals & inventory loadout, quick world controls, active mods list, and live server console."*

### Before — Default LLM Output (`Audit: 0/100 · 141 Errors, 5 Warnings`)

[Open interactive `before.html`](./examples/before-after/before.html)

![Before unslop-minecraft](./assets/before.png)

### After — Generated with `unslop-minecraft` (`Audit: 100/100 · 0 Errors, 0 Warnings`)

[Open interactive `after.html`](./examples/before-after/after.html) *(interactive: hover slots for live vanilla `#100010` tooltips, click slots or press keys `1`–`9` for hotbar selection, switch between players `k_morrison` / `m_chen`, toggle Ore UI `I/O` switches, and run `/tps`, `/list`, `/time set day`, `/save-all` in the console)*

![After unslop-minecraft](./assets/after.png)

### Side-by-Side Diff Summary

| Aspect | Before (AI Slop) | After (`unslop-minecraft`) |
| :--- | :--- | :--- |
| **Surface Grammar** | Frosted `backdrop-filter: blur`, `rounded-2xl`, neon radial glow orbs | Solid Mojang Ore UI obsidian (`#1E1E1F`, `#313233`) + stepped-corner Classic `#C6C6C6` container |
| **Pixel Grid** | Mixed arbitrary px/rem scales ("mixels"), blurred vector icons | Single locked Master Pixel Unit (`--px: 2px`), `shape-rendering="crispEdges"`, `image-rendering: pixelated` |
| **Lighting & Bevels** | Flat 1px translucent borders, blurred Gaussian shadows | Strict top-left light source: `#FFFFFF` TL / `#555555` BR raised panels, `#373737` TL / `#FFFFFF` BR sunken slots |
| **Icons & Vitals** | Unicode emojis (`⛏️ ❤️ 🍖 💎 🔥`) + rounded rainbow XP bar | Hand-crafted `16×16` integer `<rect>` SVG items, `9×9` hearts/armor/hunger with white specular glint, `182×5` segmented XP bar with 4-way black-outlined level |
| **Inventory Math** | Broken 6-column spaced rounded cards with `x1` badges | Canonical flush `9×3` + `8px` gap + `1×9` hotbar (`gap: 0`, `18×--px` pitch), stack count hidden at `1`, `13×2` durability bars, 4 equipment slots |
| **Tooltips** | None / rounded speech-bubble popovers | Canonical `#100010` stepped-corner box with `1×--px` `#505000FF → #5028007F` purple inner border, rarity colors, enchantments, `minecraft:` IDs |
| **Typography & Copy** | `Press Start 2P` body copy, gradient text, *"Next-Gen Voxel Hub ✨"*, fake `+18% ↑` KPIs | `Silkscreen` headers/buttons + `VT323` tooltips + `Noto Sans`/`JetBrains Mono` logs; zero shadow on `#404040` panel titles; grounded `TPS`, `mspt`, `Chunks`, `Seed` copy |
| **Motion & Tactility** | Slow `0.3s` transitions, floating upward hover-lift & zoom | Instant `0ms` slot overlays (`rgba(255,255,255,0.45)`), Ore UI buttons physically push **DOWN** into their 3D bottom lip on `:active` |

---

## The 24 Banned LLM Flaws (`SLOP-01` – `SLOP-24`)

| Category | Banned Rules |
| :--- | :--- |
| **Visual & Lighting** | `SLOP-01` Glassmorphism blur · `SLOP-02` Rounded corners / pills · `SLOP-03` Blurry Gaussian shadows / glow orbs · `SLOP-04` SaaS slate + rainbow gradient text · `SLOP-05` Smooth CSS gradients on blocks/buttons · `SLOP-06` Inverted/flat bevel physics · `SLOP-07` Mixels & bilinear blur · `SLOP-08` Over-noisy 2011 full-brightness dirt backgrounds |
| **Sprites & HUD** | `SLOP-09` Unicode emoji spam · `SLOP-10` Smooth thin vector icon libraries (Lucide/FA) · `SLOP-11` Lazy 2-stripe CSS grass blocks & curved SVG paths · `SLOP-12` Rounded/emoji HUD hearts & XP bars |
| **Typography & Copy** | `SLOP-13` `Press Start 2P` body copy & ambiguous small pixel glyphs · `SLOP-14` Missing, blurred, or misplaced text shadows · `SLOP-15` AI marketing hype & fake `%` trend badges · `SLOP-16` Rainbow `§`-color chaos |
| **Layout & UX** | `SLOP-17` Generic SaaS KPI dashboard template · `SLOP-18` Broken inventory grid math (non-9-col, slot gaps, `x1` badges) · `SLOP-19` Non-canonical tooltips · `SLOP-20` Syrupy transitions & upward hover-lift · `SLOP-21` Dead decorative controls · `SLOP-22` Clipped pixel borders & horizontal overflow |
| **Native Minecraft** | `SLOP-23` Java `Screen`/`AbstractContainerScreen` hardcoded coords, shadowed `#404040` labels, broken 9-slice · `SLOP-24` Bedrock JSON UI off-by-1 `nine_slice_size` & missing controller/touch sizing |

Full bad-vs-good code specifications live in [`references/slop-blacklist.md`](./references/slop-blacklist.md).

---

## Automated Slop Auditor (`scripts/audit_mc_ui.py`)

This skill ships with a **zero-dependency Python 3 auditor** so agents (and CI pipelines) can mechanically verify Minecraft UI files before shipping:

```bash
python scripts/audit_mc_ui.py examples/before-after/before.html
# Result: FAIL (AI Slop Detected)
# Score : 0/100  |  Errors: 141  |  Warnings: 5  (exit code 1)

python scripts/audit_mc_ui.py examples/before-after/after.html
# Result: PASS (Authentic Minecraft Craft)
# Score : 100/100  |  Errors: 0  |  Warnings: 0  (exit code 0)

# Machine-readable JSON output for CI / hooks:
python scripts/audit_mc_ui.py --json path/to/your-ui.tsx
```

---

## Installation

### Google Antigravity
Copy this repository into your workspace's `.agents/skills/unslop-minecraft/` (project-scoped) or `~/.gemini/config/skills/unslop-minecraft/` (global):

```bash
git clone https://github.com/<your-username>/unslop-minecraft.git .agents/skills/unslop-minecraft
```

### Claude Code / Codex / `npx skills`
```bash
# Via skills CLI
npx skills add <your-username>/unslop-minecraft

# Or clone directly into Claude Code skills
git clone https://github.com/<your-username>/unslop-minecraft.git .claude/skills/unslop-minecraft
```

### Cursor / Windsurf
Copy `SKILL.md` into `.cursor/rules/unslop-minecraft.mdc` (or `.windsurfrules`) and include the `references/` folder in your project if you want progressive lookup.

---

## Repository Structure

```text
unslop-minecraft/
├── SKILL.md                          # Core Agent Skill instructions, 24-flaw banlist & 10-step workflow
├── references/
│   ├── slop-blacklist.md             # Deep Bad-vs-Good code catalog for SLOP-01 through SLOP-24
│   ├── design-tokens.md              # Classic Java, Ore UI, §0–§f color/shadow LUTs & 3D button CSS
│   ├── pixel-art-sprites.md          # Integer-grid SVG rules, 9×9 HUD matrices, 182×5 XP bar spec
│   └── platform-guides.md            # Web/Tailwind, Fabric/NeoForge Screen, and Bedrock JSON UI guides
├── scripts/
│   └── audit_mc_ui.py                # Zero-dependency Python static auditor (0–100 score + JSON mode)
├── examples/before-after/
│   ├── before.html                   # Realistic AI-slop Minecraft dashboard (0/100)
│   ├── after.html                    # Interactive unslopped Mojang Ore UI + Classic inventory (100/100)
│   └── comparison.html               # Side-by-side banner generator
├── assets/
│   ├── before.png                    # Full-resolution screenshot of before.html
│   ├── after.png                     # Full-resolution screenshot of after.html
│   └── comparison.png                # Side-by-side GitHub README showcase banner
├── README.md
├── README.ru.md
└── LICENSE
```

## License

MIT — use freely in personal, community, modpack, launcher, and server tooling projects. Minecraft is a trademark of Mojang Synergies AB; this project is an independent open-source design skill and is not affiliated with or endorsed by Mojang or Microsoft.
