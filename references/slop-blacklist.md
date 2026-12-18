# The 24-Flaw Minecraft AI-Slop Blacklist (`SLOP-01` – `SLOP-24`)

This document is an exhaustive self-audit of the exact visual, typographic,
structural, and architectural mistakes LLMs commit by default when asked to
build Minecraft UIs. Every entry lists the **AI default**, **why it fails**,
**the hard ban**, and **the exact replacement**.

---

## A. Visual, Surface & Lighting Slop

### `SLOP-01` — Glassmorphism & Frosted Blur
- **LLM Default:**
  ```css
  /* ❌ FORBIDDEN */
  .mc-card {
    background: rgba(15, 23, 42, 0.65);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
  }
  ```
- **Why it fails:** Minecraft is a world of opaque, solid, chamfered blocks.
  Frosted iOS glass instantly signals "generic AI web app".
- **Hard Ban:** ZERO `backdrop-filter: blur(...)` anywhere in the codebase.
- **Exact Replacement:**
  ```css
  /* ✅ Ore UI solid surface */
  .ore-panel {
    background: #313233;
    border: var(--px) solid #1E1E1F;
  }

  /* ✅ Vanilla HUD / Chat unblurred pixel tint */
  .mc-chat-line {
    background: rgba(0, 0, 0, 0.5);
  }
  ```

### `SLOP-02` — Smooth Rounded Corners & Pill Badges
- **LLM Default:** `border-radius: 12px`, `rounded-xl`, `rounded-2xl`, `rounded-full`
  on cards, buttons, status badges, progress bars, and player head avatars.
- **Why it fails:** Curves and pills contradict Minecraft's orthogonal voxel
  geometry. Even Steve's head is a square `8×8` pixel grid.
- **Hard Ban:** `border-radius` MUST be `0` globally.
- **Exact Replacement:** Sharp `0px` corners for Ore UI & buttons, OR stepped
  pixel-notched corners for Classic Java containers and tooltips:
  ```css
  /* ✅ True stepped 1-pixel corner notch (scaled by --px) */
  .mc-stepped {
    border-radius: 0;
    clip-path: polygon(
      var(--px) 0, calc(100% - var(--px)) 0,
      calc(100% - var(--px)) var(--px), 100% var(--px),
      100% calc(100% - var(--px)), calc(100% - var(--px)) calc(100% - var(--px)),
      calc(100% - var(--px)) 100%, var(--px) 100%,
      var(--px) calc(100% - var(--px)), 0 calc(100% - var(--px)),
      0 var(--px), var(--px) var(--px)
    );
  }
  ```

### `SLOP-03` — Blurry Gaussian Drop Shadows & Ambient Glow Orbs
- **LLM Default:**
  ```css
  /* ❌ FORBIDDEN */
  box-shadow: 0 10px 30px rgba(34, 197, 94, 0.35);
  background: radial-gradient(circle at 20% 20%, rgba(168, 85, 247, 0.25), transparent 50%);
  ```
- **Why it fails:** Vanilla Minecraft and Mojang Ore UI never emit neon bloom or
  soft diffused blur around UI chrome.
- **Hard Ban:** Every `box-shadow` MUST have **blur-radius `0`**. Zero ambient
  glow orbs or `filter: drop-shadow(... >0px)`.
- **Exact Replacement:** Hard pixel extrusion and hard inset bevels only:
  ```css
  /* ✅ Ore UI 3D extruded green button */
  .ore-btn-primary {
    background: #3C8527;
    border: var(--px) solid #1E1E1F;
    box-shadow:
      inset 0 var(--px) 0 #6CC349,
      inset var(--px) 0 0 #52A535,
      inset calc(var(--px) * -1) 0 0 #2A641C,
      inset 0 calc(var(--px) * -2) 0 #1D4D13;
  }
  ```

### `SLOP-04` — SaaS Dark-Slate + Cyberpunk Neon Palette
- **LLM Default:** `#0F172A` / `#1E293B` (Tailwind slate), `#22C55E` / `#4ADE80`
  (neon emerald), `#A855F7` (SaaS purple), `#06B6D4` (cyber cyan), and
  `background-clip: text` gradient headlines.
- **Why it fails:** That is a generic Vercel/Linear AI template dyed green, not
  Minecraft.
- **Hard Ban:** No Tailwind blue-slate backgrounds, no neon emerald glows, no
  gradient-clipped text.
- **Exact Replacement:** Mojang neutral stone/deepslate (`#1E1E1F`, `#262627`,
  `#313233`, `#48494A`, `#C6C6C6`, `#8B8B8B`) paired with earthy Mojang Moss
  Green (`#3C8527`, highlight `#6CC349`, deep shadow `#1D4D13`).

### `SLOP-05` — Smooth CSS Gradients on Blocks & Buttons
- **LLM Default:** `background: linear-gradient(180deg, #4ade80 0%, #15803d 100%)`
  on "Minecraft Play" buttons.
- **Why it fails:** Real Minecraft buttons are flat solid planes with stepped
  pixel bevels or discrete pixel-art stone noise.
- **Hard Ban:** Zero `linear-gradient` / `radial-gradient` / `conic-gradient` on
  buttons, cards, blocks, or headings.
  - **Only 2 vanilla exceptions:**
    1. Item tooltip `1×--px` inner purple frame (`#505000FF` → `#5028007F`).
    2. Subtle dark vertical scrim behind a modal overlay (`rgba(16,16,16,0.75)`
       → `rgba(16,16,16,0.85)`).

### `SLOP-06` — Inverted or Flat Bevel Physics
- **LLM Default:** Putting `border: 2px solid #555` on inventory slots, OR
  putting `#FFFFFF` on top-left and `#373737` on bottom-right of a slot (which
  makes the slot pop OUT like a button instead of sink IN!).
- **Why it fails:** Top-left lighting physics dictate opposite polarity for
  raised vs. recessed surfaces.
- **Hard Ban:** Never invert bevel polarity or flatten recessed slots into
  uniform single-color borders.
- **Exact Replacement:**
  ```css
  /* ✅ RAISED Classic Java Container Panel */
  .mc-panel {
    background: #C6C6C6;
    border: var(--px) solid #000000;
    box-shadow:
      inset calc(var(--px) * 2) calc(var(--px) * 2) 0 #FFFFFF,
      inset calc(var(--px) * -2) calc(var(--px) * -2) 0 #555555;
  }

  /* ✅ RECESSED Classic Java Inventory Slot (18×18 native px) */
  .mc-slot {
    width: calc(var(--px) * 18);
    height: calc(var(--px) * 18);
    background: #8B8B8B;
    box-shadow:
      inset var(--px) var(--px) 0 #373737,
      inset calc(var(--px) * -1) calc(var(--px) * -1) 0 #FFFFFF;
  }
  ```

### `SLOP-07` — Mixels (Mixed Pixel Grids) & Bilinear Blur
- **LLM Default:** Rendering a `16×16` sprite at `42px` (`2.625×` non-integer
  scale!), omitting `image-rendering: pixelated`, combining `1px` borders with
  `3px` bevels and `5px` shadows on the same screen.
- **Why it fails:** Sub-pixel scaling turns crisp pixel art into muddy blur, and
  mixed pixel ratios immediately feel amateurish ("mixels").
- **Hard Ban:** Zero fractional pixel scales; zero blurred sprites.
- **Exact Replacement:** Lock `:root { --px: 2px; }` (or `3px`), make every
  sprite `calc(var(--px) * 16)` (or `8`, `9`, `12`), enforce
  `image-rendering: pixelated` on `img`/`canvas`, and `shape-rendering="crispEdges"`
  on every pixel `<svg>`.

### `SLOP-08` — Over-Noisy 2011 Fan-Site Backgrounds (The Overcorrection Trap)
- **LLM Default (when overcorrecting):** Tiling bright raw dirt/cobblestone/grass
  PNGs at 100% brightness behind body text or forms.
- **Why it fails:** Destroys visual hierarchy and fails WCAG contrast. Real
  Minecraft darkens `options_background.png` by multiplying RGB by `(64/255)` ≈
  25% brightness!
- **Hard Ban:** Never place un-darkened noisy block textures behind text.
- **Exact Replacement:** Solid `#1E1E1F` / `#262627` Ore UI backdrops, or a
  subtle dark deepslate pixel-noise pattern restricted to ≤ 22% luminance with
  ≥ 4.5:1 text contrast.

---

## B. Pixel Art, Icons & Sprite Slop

### `SLOP-09` — Unicode Emoji Spam
- **LLM Default:** `⛏️ Mining`, `🔥 Server Hot`, `❤️ 18/20`, `💎 Diamond Sword`,
  `⚙️ Settings`, `🚀 Boost TPS`.
- **Why it fails:** Emojis are glossy OS-dependent illustrations that shatter
  pixel authenticity and look identical to every AI-generated landing page.
- **Hard Ban:** ZERO Unicode emojis inside UI chrome, headings, buttons, tabs,
  badges, HUD counters, or inventory slots.
- **Exact Replacement:** Custom integer-grid pixel SVGs (`16×16` / `12×12` / `9×9`).

### `SLOP-10` — Thin Smooth Vector Icon Libraries
- **LLM Default:** Importing `lucide-react` / Heroicons with `stroke-width="1.5"`
  and `stroke-linecap="round"` next to pixelated buttons.
- **Why it fails:** Anti-aliased curved thin strokes clash violently against
  chunky opaque pixel bevels.
- **Hard Ban:** Zero smooth stroke icon libraries in Minecraft UI chrome.
- **Exact Replacement:** Pure `<rect>` pixel-grid SVG icons with
  `shape-rendering="crispEdges"` and integer coordinates (`x, y, width, height`).

### `SLOP-11` — Lazy CSS-Box "Blocks" & Curved SVG Items
- **LLM Default:** Drawing a grass block as `<div style="border-top:8px solid green; background:brown">`,
  or drawing a sword with `<path d="M2 14 C 5 11 ...">`.
- **Why it fails:** Looks like placeholder programmer art, not Minecraft.
- **Hard Ban:** Zero 2-stripe CSS rectangles pretending to be blocks; zero
  curved `<path>` / `<circle>` / `<ellipse>` elements in pixel item sprites.
- **Exact Replacement:** Authentic 16×16 multi-shade pixel matrices with
  1-pixel dark outlines, stepped overhangs (grass blades hanging unevenly over
  dirt), and highlight pixels. See [pixel-art-sprites.md](./pixel-art-sprites.md).

### `SLOP-12` — Non-Canonical HUD Vitals
- **LLM Default:** Rendering player HP as `❤️ 18/20` or a red rounded pill bar,
  and XP as a glowing green rounded progress bar (`border-radius: 999px`).
- **Why it fails:** Minecraft's hearts, armor, hunger shanks, and segmented
  `182×5` XP bar are among the most iconic UI elements in gaming history.
- **Hard Ban:** No emoji vitals, no rounded XP bars, no un-outlined XP numbers.
- **Exact Replacement:**
  - `9×9` pixel hearts (full, half, empty) with 2-pixel white specular glint.
  - `9×9` pixel armor chestplates & hunger shanks.
  - `182×5` (or crisp segmented `18-cell`) `#80FF20` pixel XP track with
    centered `#80FF20` level text carrying a **4-way 1px black outline**
    (`-2px 0 #000, 2px 0 #000, 0 -2px #000, 0 2px #000`).

---

## C. Typography & Copy Slop

### `SLOP-13` — `Press Start 2P` Body-Copy Abuse
- **LLM Default:** Applying `font-family: 'Press Start 2P', cursive` to
  paragraphs, table cells, logs, tooltips, and tiny `10px` labels.
- **Why it fails:** `Press Start 2P` is wide, square, 1980s Namco arcade type —
  it causes extreme horizontal bloat and eyestrain, and looks nothing like
  Mojangles / Minecraft Seven / Minecraft Ten.
- **Hard Ban:** NEVER use `Press Start 2P` for body text, logs, descriptions, or
  labels under `24px` (better: avoid it altogether).
- **Exact Replacement:**
  - **Display / Headings / Buttons / Numerals:** `Silkscreen`, `Minecraftia`, or
    `Monocraft` at exact integer pixel sizes (`12px`, `16px`, `20px`, `24px`).
    *(Avoid `Pixelify Sans` at small sizes `12px–16px`, where `'2'`/`'8'` and
    `'C'`/`'O'` become visually ambiguous.)*
  - **Classic Tooltips & Container Titles:** `VT323` (`18px–22px`) or authentic
    Mojangles bitmap fonts with crisp mixed-case legibility.
  - **Ore UI Descriptions & Console Logs:** `Noto Sans` / `JetBrains Mono`
    (matching Mojang's actual Bedrock Ore UI pairing of Minecraft Ten + Noto Sans).

### `SLOP-14` — Missing, Blurred, or Misplaced Text Shadows
- **LLM Default:** Either forgetting hard pixel shadows on light text over
  stone/HUD backgrounds, adding blurry `text-shadow: 0 2px 8px rgba(0,0,0,0.7)`,
  OR adding drop shadows to `#404040` titles inside `#C6C6C6` Classic panels.
- **Hard Ban:** Zero blurred text shadows (`blur > 0`). Zero text shadow on
  `#404040` Classic container titles.
- **Exact Replacement:**
  - Dark / Button / HUD / Tooltip text: `text-shadow: var(--px) var(--px) 0 <quarter-brightness-hex>;`
    (e.g., `#FFFFFF` → `#3F3F3F`, `#E0E0E0` → `#383838`, `#FFFF55` → `#3F3F15`).
  - Classic `#C6C6C6` panel headings: `color: #404040; text-shadow: none;`.

### `SLOP-15` — AI Marketing & "Gamer Cringe" Copy
- **LLM Default:**
  - *"✨ CraftVerse AI — Next-Gen Voxel Experience"*
  - *"Elevate your server with blazing-fast redstone analytics!"*
  - Badges: `🔥 POPULAR`, `✨ PRO TIER`, `⚡ 99.99% UPTIME`
  - Fake trend arrows: `+18.4% from yesterday ↑`
- **Why it fails:** Mojang's voice is dry, grounded, literal, and understated.
  Hype copy destroys immersion instantly.
- **Hard Ban:** Ban all SaaS buzzwords (`Next-Gen`, `Elevate`, `Unleash`,
  `Blazing Fast`, `Seamless`, `Powered by`, `AI-Driven`), fake `%` trend pills,
  and AI cliché names (`Aether`, `Nexus`, `Nova`, `CraftVerse`, `VoxelAI`).
- **Exact Replacement:** Grounded Minecraft labels (`Ironvale SMP`,
  `1.21.4 Fabric`, `Survival · Hard`, `20.0 TPS · 11.4 mspt`, `14 / 40 Players`,
  `Seed: -4189203481`, `Save World`, `Done`, `Back to Game`).

### `SLOP-16` — Rainbow `§`-Color Chaos
- **LLM Default:** Making card 1 green, card 2 cyan, card 3 gold, card 4 purple,
  card 5 red just because Minecraft has 16 color codes.
- **Why it fails:** Everything screams for attention; nothing has hierarchy.
- **Hard Ban:** Maximum ONE primary interactive accent (`#3C8527` Moss Green)
  plus neutral stone surfaces (~85% of viewport). Semantic colors (Redstone red,
  Gold, Aqua) ONLY where domain semantics demand them (HP, warnings, rare items,
  vanilla chat prefixes).

---

## D. Layout, Inventory Math & UX Slop

### `SLOP-17` — Generic SaaS Dashboard & Bento Template
- **LLM Default:** Left glass sidebar + 4 equal rounded KPI cards on top + giant
  gradient hero banner + 3 pricing/feature cards.
- **Why it fails:** It is a Stripe/Linear clone in a green Halloween costume.
- **Hard Ban:** Never open a Minecraft control panel with 4 generic SaaS KPI
  cards containing sparklines or "+X% ↑" trend chips.
- **Exact Replacement:** Use genuine Minecraft UI archetypes:
  - Ore UI top navigation bar + split-pane detail view (Server World + Inspector)
  - Classic `#C6C6C6` beveled container panel
  - Multiplayer server-row list with `64×64` server icon & 5-bar green pixel ping meter
  - Diegetic F3 telemetry rows (`rgba(0,0,0,0.45)` flush bars)

### `SLOP-18` — Broken Inventory Grid Math & Slot Anatomy
- **LLM Default:** 5- or 6-column inventory grids with `gap: 12px`, giant
  `64px` rounded cards, stack count shown as `"x1"` in a floating pill badge,
  no durability bar.
- **Why it fails:** Every Minecraft player has `9 × 3 + 9` muscle memory.
- **Hard Ban:** Non-9-column inventories, spaced-out slot gaps, showing count
  for `1` item, or rounded durability bars.
- **Exact Replacement:**
  - `display: grid; grid-template-columns: repeat(9, calc(var(--px) * 18)); gap: 0;`
  - Exact `calc(var(--px) * 4)` vertical gap between the 27-slot main inventory
    and the 9-slot hotbar.
  - Stack count bottom-right (`2`–`64`), hidden when `=== 1`.
  - Durability bar: `calc(var(--px) * 13)` wide, `calc(var(--px) * 2)` tall,
    `#000000` track with top `1×--px` colored fill.

### `SLOP-19` — Broken Item Tooltip Anatomy
- **LLM Default:** Rounded dark-gray tooltip with a CSS triangle arrow,
  fade-in animation, and generic prose.
- **Hard Ban:** No rounded tooltips, no speech-bubble pointer triangles, no
  slow fade-in.
- **Exact Replacement:** Canonical `#100010` (`rgba(16, 0, 16, 0.94)`) stepped-corner
  box, `1×--px` vertical inner border (`#505000FF` top → `#5028007F` bottom),
  instant snap positioning, vanilla rarity title color, `#AAAAAA` enchantments,
  `#5555FF` / `#55FF55` stats, `#555555` `minecraft:<id>`.

### `SLOP-20` — Syrupy Transitions & Floating Hover-Lift Cards
- **LLM Default:** `transition: all 0.3s ease` + `:hover { transform: translateY(-4px) scale(1.02); }`.
- **Why it fails:** Floating springy hover cards feel like an e-commerce store,
  not tactile stone/wood blocks.
- **Hard Ban:** Zero hover-lift (`translateY(-...)` or `scale(>1)`) on cards or
  buttons. Zero transitions longer than `80ms` on UI controls.
- **Exact Replacement:**
  - Classic slot hover: instant `rgba(255, 255, 255, 0.5)` inner overlay.
  - Ore UI button hover: crisp surface brighten / `#FFFFFF` outer focus frame.
  - Ore UI button `:active`: **depress DOWN** (`translateY(calc(var(--px) * 2))`
    while bottom 3D lip collapses to `0px`)!

### `SLOP-21` — Dead / Decorative Fake Controls
- **LLM Default:** Tabs that don't switch, console inputs that don't execute,
  inventory slots that don't hover/select, toggles that don't toggle.
- **Hard Ban:** Never ship non-functional decorative controls in an interactive
  interface. Every visible tab, button, toggle, slot, and input must respond
  cleanly (including keyboard `Tab` focus and `1`–`9` hotbar keys where applicable).

### `SLOP-22` — Clipped Pixel Borders & Viewport Overflow
- **LLM Default:** Putting extruded Ore UI buttons or outer `#000000` frames
  inside tight `overflow: hidden` containers that chop off the bottom lip or
  right border, or hardcoding `1100px` widths that force horizontal scrollbars.
- **Hard Ban:** Zero clipped bevels/borders, zero unintended horizontal scroll
  at `1280px` desktop or `375px` mobile. Always account for outer border +
  extrusion height in layout spacing.

---

## E. Platform-Specific Minecraft GUI Slop

### `SLOP-23` — Java Mod GUI (`Screen` / `AbstractContainerScreen`) Slop
- **LLM Default:** Drawing widgets at fixed `x = 120` ignoring `leftPos`/`topPos`,
  passing `shadow = true` to `guiGraphics.drawString()` on `#C6C6C6` panels,
  stretching whole background PNGs instead of 9-slice sprites (`blitSprite`),
  forgetting `enableScissor()` on scroll lists or `renderTooltip()` at the end
  of `render()`.
- **Hard Ban:** Always anchor to `leftPos`/`topPos`, pass `false` for shadow on
  `#404040` panel titles, use 9-slice sprite metadata (`.mcmeta`), clip scroll
  regions, and render tooltips last.

### `SLOP-24` — Bedrock JSON UI Slop
- **LLM Default:** Wrong `nine_slice_size` `[left, top, right, bottom]` vectors
  (stretching 1px corners into smears), hardcoded pixel widths ignoring
  `"100%"` / `"fill"` / `"100%c"`, missing gamepad/touch `focus_enabled` and
  `$pressed_button_name` bindings.
- **Hard Ban:** Always match `nine_slice_size` strictly to the texture's actual
  non-stretching border pixels (including corner notches), use responsive JSON UI
  sizing tuples, and bind focus/pressed states cleanly.
