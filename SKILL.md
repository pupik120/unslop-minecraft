---
name: unslop-minecraft
description: >-
  Eliminate generic AI-slop aesthetics when designing, building, or refactoring
  Minecraft interfaces — including web launchers, server panels, modpack hubs,
  wiki/crafting tools, inventory viewers, Java Mod GUIs (Fabric/NeoForge), and
  Bedrock JSON UI. Enforces strict pixel-grid discipline, authentic Mojang
  Classic GUI / Ore UI palettes, top-left bevel physics, crisp 16x16 pixel
  sprites, canonical inventory math, and a 24-rule zero-tolerance banlist
  against LLM design habits. Use whenever creating or auditing any
  Minecraft-themed UI.
license: MIT
compatibility: antigravity, claude-code, cursor, codex, windsurf
---

# Unslop Minecraft — Authentic Mojang UI Craft Skill

LLMs fail at Minecraft UI in a predictable, embarrassing way: they generate a
generic dark-slate Tailwind SaaS dashboard (`rounded-2xl`, `backdrop-blur`,
neon emerald/purple gradients, emoji spam, `Press Start 2P` body copy, "+18% ↑"
KPI cards) and slap a grass-block emoji on it. Or, when corrected, they
overcorrect into an unreadable 2011 fan site with full-contrast tiled dirt
behind yellow text.

This skill **forbids both**. Every rule below is derived from a direct
self-audit of actual LLM failure modes when generating Minecraft interfaces.

---

## The Contract

1. **Preserve the product, purge the slop.** Keep all requested features, data,
   and user workflows intact. Replace every generic SaaS reflex with deliberate
   Minecraft spatial grammar, color, typography, and tactile physics.
2. **Pick ONE canonical aesthetic mode before writing a single line of code.**
   Never mash frosted SaaS cards, 8-bit arcade neon, and Classic Java textures
   into the same screen.
3. **Lock a single Master Pixel Unit (`--px`).** Every border, bevel, corner
   notch, sprite pixel, and slot spacing MUST be an exact integer multiple of
   `--px` (`2px` or `3px`). Mixed pixel scales ("mixels") are strictly illegal.
4. **Verify mechanically and visually.** Run [scripts/audit_mc_ui.py](./scripts/audit_mc_ui.py)
   on generated UI files and visually inspect the rendered output before
   declaring completion.

---

## Step 0: Choose One Canonical Minecraft Mode

Commit to ONE mode for the entire interface:

| Mode | When to Use | Core Surface Grammar |
| :--- | :--- | :--- |
| **1. Classic Java GUI** | Inventories, crafting tables, furnaces, enchanting, mod config screens, wiki recipe calculators | `#C6C6C6` beveled container frame (`#FFFFFF` TL, `#555555` BR, `#000000` stepped outer border), flush `18×18` recessed `#8B8B8B` slots, `#404040` shadowless headers, `200×20` stone buttons, `#100010` purple-rimmed tooltips |
| **2. Modern Ore UI** | Launchers, server panels, realm/world managers, modpack hubs, marketplace/settings dashboards | Mojang Bedrock / Launcher obsidian surfaces (`#1E1E1F`, `#262627`, `#313233`, `#48494A`), chunky 3D extruded push-down buttons (`#3C8527` Moss Green primary, `#D0D1D4` Iron secondary, `#C33636` Redstone danger), crisp `2px` hard borders, `I / O` notch switches, high-contrast `#FFFFFF` focus outlines |
| **3. Diegetic In-World HUD** | Overlays, title screens, server status panoramas, live telemetry / F3 panels, stream HUDs | Darkened panorama or world backdrop, bottom-center 9-slot hotbar + `9×9` pixel vitals (hearts, armor, hunger) + `182×5` segmented XP bar, `rgba(0,0,0,0.5)` solid chat strip, top-right F3 debug telemetry rows |

**Allowed Hybrid Rule (Ore UI Shell + Classic Container Viewport):**
An **Ore UI** app shell (e.g., a Server Control Panel or World Inspector) MAY
embed a **Classic Java `#C6C6C6` Container** (e.g., live player inventory or
chest viewer) ONLY IF:
- Both share the **exact same `--px` Master Pixel Unit** (`2px` or `3px`).
- The Classic container is clearly isolated inside its own canonical `#000000`
  stepped-corner frame — just like Minecraft rendering an inventory modal over
  a dark dimmed world.
- Zero glassmorphism, zero rounded corners, and zero glow effects exist
  anywhere in either layer.

Full hex tokens, shadow formulas, and bevel geometry are specified in
[references/design-tokens.md](./references/design-tokens.md).

---

## The 24 Forbidden LLM Flaws (Zero-Tolerance Banlist)

Every single item below is a documented LLM default habit. **NONE of these are
permitted.** For bad-vs-good code examples of all 24 rules, read
[references/slop-blacklist.md](./references/slop-blacklist.md).

### A. Visual, Surface & Lighting Slop
- **`SLOP-01` Glassmorphism & Backdrop Blur:** NEVER use `backdrop-filter: blur()`,
  frosted translucent glass panels, or Safari-style translucent sidebars.
  Minecraft translucency is ONLY crisp unblurred pixel tint (`rgba(0,0,0,0.5)`
  for chat/HUD, `#F0100010` for tooltips).
- **`SLOP-02` Smooth Rounded Corners & Pill Shapes:** NEVER use `border-radius`
  (`> 0px`, `rounded-md/lg/xl/2xl/full`) on panels, cards, buttons, inputs,
  progress bars, badges, or avatars. Use `border-radius: 0` or true stepped
  pixel-notched corners (via `clip-path` or 9-slice border sprites).
- **`SLOP-03` Blurry Gaussian Drop Shadows & Neon Glows:** NEVER use blurred
  `box-shadow` (blur radius `> 0`), ambient emerald/purple radial glow orbs,
  or `filter: drop-shadow()` with non-zero blur. Every shadow in Minecraft is a
  **hard-edged `0`-blur pixel offset** (e.g., `0 4px 0 #1D4D13`).
- **`SLOP-04` SaaS Slate + Cyberpunk Neon Palette:** NEVER use Tailwind
  `#0F172A` / `#1E293B` SaaS dark blue-slate, neon `#22C55E` / `#4ADE80` glows,
  purple/cyan synthwave accents, or `background-clip: text` rainbow gradients.
  Use authentic Mojang neutral stone (`#1E1E1F`, `#313233`, `#48494A`, `#C6C6C6`,
  `#8B8B8B`) and earthy Mojang green (`#3C8527` / `#52A535`).
- **`SLOP-05` Smooth CSS Gradients on Blocks & Buttons:** NEVER paint buttons,
  cards, or grass/stone blocks with `linear-gradient(...)` or `radial-gradient(...)`.
  Use solid flat pixel fills + stepped hard bevels OR pixel-art noise textures.
  *(The ONLY two legal vanilla gradients are the `1×--px` inner tooltip border
  `#505000FF → #5028007F` and the subtle dark screen-dimming backdrop behind
  pause/inventory modals.)*
- **`SLOP-06` Inverted or Flat Bevel Physics:** Light in Minecraft ALWAYS comes
  from the **top-left**.
  - **Raised** (panels, buttons, tabs): LIGHT on Top & Left (`#FFFFFF` / lighter
    shade), DARK on Bottom & Right (`#555555` / `#1D4D13`).
  - **Recessed** (inventory slots, text inputs, bar tracks, scroll wells): DARK
    on Top & Left (`#373737` / `#181819`), LIGHT on Bottom & Right (`#FFFFFF` /
    `#5A5B5E`).
  NEVER draw flat uniform-border slots or put white highlights on the top edge
  of a sunken slot.
- **`SLOP-07` Mixels (Mixed Pixel Grids) & Bilinear Blur:** NEVER mix different
  pixel resolutions on one screen (e.g., `1px` thin hairline borders next to
  `3px` chunky sprites next to `1.5px` scaled textures). Define one integer
  `--px` (`2px` or `3px`), force `image-rendering: pixelated` on all bitmaps
  and canvases, and use `shape-rendering="crispEdges"` on all pixel SVGs.
- **`SLOP-08` Over-Noisy 2011 Fan-Site Backgrounds (The Overcorrection Trap):**
  NEVER tile full-brightness dirt, cobblestone, or grass textures behind body
  text. Authentic Minecraft menus darken dirt/stone backdrops to **20–30%
  brightness** (`#404040` multiply tint, matching vanilla `options_background`),
  maintaining WCAG AA+ (≥ 4.5:1) contrast on all text.

### B. Pixel Art, Icons & Sprite Slop
- **`SLOP-09` Unicode Emoji Spam in UI Chrome:** NEVER put `⛏️ ⚔️ 🔥 ✨ 💎 🛡️ ❤️ 🍖 🚀`
  emojis in headings, nav items, buttons, badges, stat cards, or inventory slots.
  Zero emojis in UI chrome.
- **`SLOP-10` Thin Rounded Vector Icon Libraries:** NEVER drop 1.5px-stroke
  rounded Lucide, Heroicons, or FontAwesome vector icons inside a chunky pixel
  Minecraft UI. Every icon MUST be a crisp integer-grid pixel-art SVG
  (`16×16`, `12×12`, or `8×8` viewBox with `<rect>` pixels only, ZERO curves,
  ZERO `<circle>`, ZERO diagonal strokes). See
  [references/pixel-art-sprites.md](./references/pixel-art-sprites.md).
- **`SLOP-11` Lazy Two-Stripe CSS Blocks & Smooth Vector Items:** NEVER draw a
  "grass block" as a green top border over a brown div, NEVER draw isometric
  smooth-polygon cubes with gradients, and NEVER draw a "heart" or "sword" with
  curved SVG paths. Render authentic pixel-grid sprites with proper dithering,
  dark pixel outlines, and specular highlight pixels.
- **`SLOP-12` Non-Canonical HUD Vitals (Rounded Bars & Wrong Counters):**
  - Hearts MUST be `9×9` pixel sprites (black outline, `#FF1313` fill, 2px white
    top-left glint, exact half-heart and dark empty container states).
  - XP bar MUST be a crisp `182×5` (scaled by `--px`) segmented pixel track
    with `#80FF20` fill and a centered `#80FF20` level numeral with a **4-way
    solid black pixel outline** (not a bottom-right shadow, and NEVER a rounded
    pill progress bar).

### C. Typography & Copy Slop
- **`SLOP-13` `Press Start 2P` Body-Copy Abuse:** NEVER use `Press Start 2P`
  for body text, tables, logs, descriptions, or compact labels. It is an 80s
  arcade font (too wide, all-caps feel, illegible at small sizes) — NOT
  Minecraft's typeface. Use crisp blocky pixel fonts (`Silkscreen`,
  `Minecraftia`, `Monocraft`) for display headers, buttons, and numerals at
  exact integer multiples (`12px`, `16px`, `20px`, `24px`), `VT323` (`18px–22px`)
  for Classic tooltips/titles, and clean `Noto Sans` / `JetBrains Mono` for
  dense Ore UI descriptions and console logs. *(Avoid small `Pixelify Sans`
  at `12px–16px`, where `'2'`/`'8'` and `'C'`/`'O'` become ambiguous.)*
- **`SLOP-14` Missing, Blurred, or Misplaced Text Shadows:**
  - Text on dark surfaces, stone buttons, Ore UI buttons, chat, and HUD MUST use
    a **hard 0-blur `1×--px` bottom-right shadow** darkened to **25% RGB
    channel brightness** (`color >> 2`, e.g., `#FFFFFF → #3F3F3F`,
    `#FFFF55 → #3F3F15`).
  - Container titles (`#404040`) on Classic `#C6C6C6` panels MUST have **NO text
    shadow** (vanilla rule).
  - NEVER use blurry `text-shadow: 0 2px 6px rgba(0,0,0,0.8)`.
- **`SLOP-15` AI Marketing / "Gamer Cringe" Copy:** NEVER write SaaS hype copy
  (*"Elevate your blocky adventure"*, *"Next-Gen Voxel Hub"*, *"Unleash
  limitless creativity"*, *"Powered by Quantum Redstone"*, *"🔥 HOT"*, *"✨ NEW"*,
  *"⚡ BLAZING FAST"*), or AI cliché names (*Aether*, *Nexus*, *Nova*, *CraftVerse*,
  *BlockForge Ultra*). Use dry, authentic Minecraft terminology: `Survival`,
  `Hard`, `1.21.4 Fabric`, `20.0 TPS`, `11.4 mspt`, `4,812 Chunks`, `Seed`,
  `Whitelist`, `Save World`, `Done`, `Cancel`.
- **`SLOP-16` Rainbow Formatting Abuse:** NEVER color every panel or card with a
  different `§` color (emerald card + diamond card + gold card + amethyst card
  + redstone card). Maintain strict **85 / 10 / 5 visual discipline**: neutral
  stone/obsidian surfaces dominate; Mojang Green `#3C8527` is reserved for the
  primary action; semantic colors appear strictly for real status, rarity, or
  item fidelity.

### D. Layout, Inventory Math & UX Slop
- **`SLOP-17` Generic SaaS Dashboard & Fake KPI Trend Cards:** NEVER default to
  the 4-column SaaS stat-card grid with fake percentage badges (`+18% from last
  week ↑`), floating marketing hero banners, or Bento-grid feature showcases
  when building a Minecraft tool/launcher/panel. Use real Minecraft spatial
  archetypes: Ore UI split-pane inspector, top tab strip, classic beveled
  container modal, server-row list (like Multiplayer screen), or F3 telemetry
  strip.
- **`SLOP-18` Broken Inventory Grid Math & Slot Anatomy:**
  - Vanilla inventories are **9 columns wide**: `3×9` main inventory (27 slots)
    + a `4×--px` vertical separator + `1×9` hotbar (9 slots). NEVER invent 5-,
    6-, or 8-column grids with wide `12px` card gaps.
  - Slots sit **flush (`gap: 0`)** edge-to-edge on an `18×--px` pitch (`1px`
    recessed bevel + `16×16` inner item socket).
  - Stack count sits bottom-right in `#FFFFFF` with `#3F3F3F` hard shadow, and
    is **hidden when count === 1**.
  - Durability bar sits at the bottom of damaged items: `13×--px` wide, `2×--px`
    tall (`1px` colored bar green→yellow→red over a solid `#000000` track).
- **`SLOP-19` Broken Tooltip Anatomy:** Hovering an item MUST NOT show a rounded
  white/gray CSS tooltip with a triangular speech-bubble arrow (`::after`). Use
  the canonical stepped-corner `#100010` (`94%` alpha) box with a crisp `1×--px`
  vertical purple inner border (`#505000FF → #5028007F`), rarity-colored title
  (`#FFFFFF` Common, `#FFFF55` Uncommon, `#55FFFF` Rare, `#FF55FF` Epic),
  `#AAAAAA` enchantments, `#5555FF` / `#55FF55` attribute modifiers, and
  `#555555` `minecraft:<id>` footer.
- **`SLOP-20` Syrupy SaaS Transitions & Floating Hover-Lift Cards:** NEVER put
  `transition: all 0.3s cubic-bezier(...)` or `transform: translateY(-4px) scale(1.03)`
  on Minecraft cards or buttons. Minecraft UI is **instantaneous or crisp-stepped
  (`0ms–60ms`)**:
  - Classic Java slot hover: instant `rgba(255,255,255,0.5)` inner overlay.
  - Classic Java button hover: instant `#FFFFFF` 1px outer focus border (modern)
    or `#FFFFA0` text tint.
  - Ore UI 3D button press (`:active`): face translates **DOWN** into the
    extruded bottom lip (`translateY(4px)` while collapsing bottom lip from
    `4px` to `0px`) — physical push-in, NEVER float-up!
- **`SLOP-21` Dead / Decorative Fake Controls:** Every visible tab, toggle
  switch, console command prompt, inventory slot, and action button in an
  interactive prototype MUST actually work (state change, hover tooltip,
  command output, keyboard focus `Tab` / `1-9` hotbar selection).
- **`SLOP-22` Clipped Pixel Borders & Viewport Overflow:** NEVER slice off a
  button's bottom 3D lip or a container's outer `1×--px` black border inside an
  `overflow: hidden` wrapper without reserving exact border/extrusion clearance.
  Maintain clean layout across desktop (`1280px–1440px`) and narrow viewports
  without horizontal page scroll.

### E. Platform-Specific Minecraft GUI Slop
- **`SLOP-23` Java Mod GUI (`Screen` / `AbstractContainerScreen`) Slop:** NEVER
  hardcode raw screen coordinates instead of `leftPos`/`topPos`, NEVER render
  `#404040` container labels with `dropShadow = true`, NEVER stretch a single
  texture instead of 9-slice sprites (`blitSprite`), and NEVER omit
  `renderTooltip()` or `enableScissor()` on scrollable lists.
- **`SLOP-24` Bedrock JSON UI Slop:** NEVER guess `nine_slice_size` vectors
  (off-by-1 stretches corner pixels), NEVER hardcode absolute screen px sizes
  breaking touch/gamepad scaling, and NEVER omit focus/gamepad navigation rules.

Platform implementation checklists live in
[references/platform-guides.md](./references/platform-guides.md).

---

## The 10-Step Ordered Redline Workflow

When creating a new Minecraft UI or unslopping an existing one, execute these
passes **in strict order**:

1. **Mode & Grid Lock:** Choose Mode 1 (Classic Java), Mode 2 (Ore UI), or Mode
   3 (Diegetic HUD). Declare `--px: 2px` (or `3px`) as root CSS token. Zero out
   `border-radius` globally.
2. **Surface & Glow Purge:** Strip every `backdrop-filter`, `border-radius > 0`,
   blurred `box-shadow`, `linear-gradient` on surfaces/text, and SaaS slate hex.
   Apply authentic Mojang surface hierarchy.
3. **Bevel & Extrusion Pass:** Apply strict top-left lighting physics to every
   panel, button, tab, recessed slot, input box, and scrollbar track. Verify
   raised vs. sunken polarity on every control.
4. **Background & Contrast Discipline:** Ensure any block/stone backdrop texture
   is darkened to ≤ 30% luminance (`#404040` tint) or flat obsidian (`#1E1E1F`).
   Confirm ≥ 4.5:1 text contrast everywhere.
5. **Sprite & Icon Replacement:** Delete 100% of Unicode emojis and smooth
   vector icon libraries. Replace with integer-grid `<svg shape-rendering="crispEdges">`
   pixel sprites (`16×16` items/blocks, `9×9` HUD vitals, `12×12` UI glyphs).
6. **Typography & Hard Shadow Pass:** Remove `Press Start 2P` from body/UI copy.
   Set pixel display headers at exact integer sizes, readable UI copy in crisp
   sans/mono, quarter-brightness `1×--px` bottom-right shadows on dark/button
   text, and ZERO shadow on `#404040` Classic container titles.
7. **Copy & Domain Scrub:** Rewrite every headline, badge, metric, and button
   into dry, authentic Minecraft language. Delete fake percentages (`+18% ↑`),
   marketing hype, and cliché AI names.
8. **Layout & Canonical Math:** Enforce 9-column flush (`gap: 0`) `18×--px`
   inventory grids, `4×--px` hotbar gap, bottom-right stack counts (hidden at
   1), `13×2` durability bars, and authentic split-pane / server-list layouts.
9. **Tactile Interaction & Tooltip Pass:** Implement zero-blur instant hover
   overlays, physical push-down Ore UI `:active` states, crisp `#FFFFFF` focus
   rings, stepped-corner `#100010` + purple-rimmed item tooltips, and live
   interactive controls.
10. **Automated Audit & Visual Inspection:**
    - Run the slop auditor:
      ```bash
      python scripts/audit_mc_ui.py path/to/your-ui.html
      ```
    - Resolve EVERY `ERROR` (exit code must be `0`) and review every `WARN`.
    - Render the live UI in a browser, take a screenshot, and visually inspect
      for mixels, clipped borders, broken bevel polarity, contrast issues, or
      overflow.

---

## Reference Index (Progressive Disclosure)

Load these companion files on demand when you need deep specs or code recipes:

- [references/slop-blacklist.md](./references/slop-blacklist.md) — All 24 banned
  flaws (`SLOP-01`..`SLOP-24`) with concrete Bad vs. Good code snippets.
- [references/design-tokens.md](./references/design-tokens.md) — Exact Classic
  Java, Ore UI, vanilla `§0`–`§f` color & shadow LUTs, bevel CSS mixins, and
  9-slice geometry.
- [references/pixel-art-sprites.md](./references/pixel-art-sprites.md) — Exact
  pixel grids and SVG crafting recipes for hearts, armor, hunger, XP bar, grass
  blocks, tools, and stepped corners.
- [references/platform-guides.md](./references/platform-guides.md) — Deep rules
  for Web (HTML/CSS/React/Tailwind), Java Mod GUIs (Fabric/NeoForge), and
  Bedrock JSON UI.
- [scripts/audit_mc_ui.py](./scripts/audit_mc_ui.py) — Zero-dependency Python
  static auditor that scores Minecraft UIs and fails on banned slop patterns.
