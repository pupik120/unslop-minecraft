# Pixel Art & Sprite Engineering Guide

Never use Unicode emojis (`⛏️`, `❤️`, `💎`) or curved thin-stroke vector icon
libraries (`lucide`, `heroicons`, `fontawesome`) in Minecraft interfaces.
Every icon, item, block, and HUD vital MUST be crafted on an explicit integer
pixel grid.

---

## 1. Golden Rules for Pixel-Art SVGs

1. **Always set `shape-rendering="crispEdges"`** on the root `<svg>`.
2. **Integer `viewBox` only:**
   - Standard Minecraft items & blocks: `viewBox="0 0 16 16"`
   - Vanilla HUD vitals (Heart, Armor, Hunger): `viewBox="0 0 9 9"`
   - Small Ore UI glyphs (Play, Stop, Settings, Search, Mod, Chevron): `viewBox="0 0 12 12"` or `viewBox="0 0 16 16"`
3. **Pure `<rect>` primitives ONLY:**
   - Every pixel or contiguous horizontal pixel strip uses `<rect x="int" y="int" width="int" height="int" fill="#HEX"/>`.
   - **ZERO `<path>` curves (`C`, `Q`, `A`), ZERO `<circle>`, ZERO `<ellipse>`, ZERO `stroke-linecap="round"`, ZERO `<linearGradient>` inside sprites.**
4. **Integer CSS Sizing Locked to `--px`:**
   - A `16×16` sprite MUST be rendered at `width: calc(var(--px) * 16); height: calc(var(--px) * 16);` (e.g. `32×32` at `--px: 2px`, `48×48` at `--px: 3px`).
   - A `9×9` heart MUST be rendered at `width: calc(var(--px) * 9); height: calc(var(--px) * 9);` (`18×18` at `2x`).
   - NEVER size a `16×16` sprite to `20px` or `28px` (`1.25×` / `1.75×` creates uneven pixel rows/columns — mixels!).
5. **Authentic Pixel Shading & Outlines:**
   - Dark outer outline (1 pixel thick) around every item silhouette (dark tinted outline like `#1B1410` or `#0E2C28`, or pure `#000000` for HUD vitals).
   - 3-tone shading minimum: **highlight** (top-left), **midtone** (core), **shadow** (bottom-right).
   - Specular glint pixel (`#FFFFFF` or pale tint) on gems, hearts, and metal blades.

---

## 2. Canonical Vanilla HUD Sprites (Exact `9×9` Pixel Matrices)

### Full Heart (`9×9`)
```text
. K K . . . K K .
K R R K . K R R K
K R W R K R R R K
K R R R R R R D K
K R R R R R R D K
. K R R R R D K .
. . K R R D K . .
. . . K D K . . .
. . . . K . . . .
```
Legend:
- `K` = `#000000` (1px outer outline)
- `W` = `#FFFFFF` (top-left specular glint pixel — essential for authentic Minecraft look!)
- `R` = `#FF1313` (heart red)
- `D` = `#B80000` (bottom-right inner shadow)
- Half heart: fill columns `0..4` with heart red, columns `5..8` with empty interior `#2B1414` (keeping outer `K` outline intact!).
- Empty heart: entire interior `#2B1414` with `K` outline.

### Full Armor Chestplate (`9×9`)
```text
. K K . . . K K .
K H H K K K H L K
K H L L L L L D K
K L L L L L D D K
K L L L L L D D K
. K L L L D D K .
. K L L L D D K .
. K L L L D D K .
. . K K K K K . .
```
Legend: `K = #000000`, `H = #FFFFFF`, `L = #CFD2D6`, `D = #7E8287`, Empty = `#2A2C2F`.

### Full Hunger Shank (`9×9`)
```text
. . . . K K K . .
. . . K M M H K .
. . K M M M M K .
. . K M M M D K .
. K B K M D K . .
K B B K K K . . .
K B W B K . . . .
. K B K . . . . .
. . K . . . . . .
```
Legend: `K = #000000`, `H = #DF9458`, `M = #BA6830`, `D = #7E3E1C`, `B = #D9CBB0`, `W = #FFFFFF`, Empty = `#2A221C`.

---

## 3. Canonical `182×5` Segmented XP Bar

Never draw a rounded pill progress bar for XP! Authentic Minecraft XP bar:
- Outer `1×--px` black `#000000` border around a `182×5` native-pixel bar (`180×3` interior).
- Divided visually into **18 crisp segments** with dark vertical ticks (`#182414`) every `10×--px`.
- Empty track: `#23301D` with subtle dark bottom row `#192214`.
- Filled portion: top row `#A8FF5E`, center row `#80FF20`, bottom row `#44A810`.
- Centered level number in `#80FF20` floating slightly above the bar center with a **4-way `1×--px` solid `#000000` outline**:
  ```css
  .mc-xp-level {
    color: #80FF20;
    text-shadow:
      calc(var(--px) * -1) 0 0 #000000,
      var(--px) 0 0 #000000,
      0 calc(var(--px) * -1) 0 #000000,
      0 var(--px) 0 #000000;
  }
  ```

---

## 4. Authentic `16×16` Pixel Block & Item Guidelines

- **Grass Block Icon (`16×16`):** Must NOT be a straight horizontal green stripe over solid brown! Use **stepped hanging grass overhangs** (varying depth rows 4–7), dithered multi-tone grass greens (`#5E9D34`, `#4B8428`, `#76B843`, `#3B6B1E`), and speckled multi-tone dirt browns (`#866043`, `#6B4E35`, `#9C7453`, `#593D28`, plus 2–3 tiny `#7A7A7A` pebble pixels!).
- **Tools & Swords (`16×16`):** Always oriented **diagonally from bottom-left (handle) to top-right (blade/head)** — exact vanilla Minecraft item orientation!
  - Handle: dark oak `#4A3219` / `#6E4B26` / `#8F6538` diagonal stick pixels.
  - Diamond blade: `#1A4E4A` dark outline, `#2CBAA8` / `#4AEDD9` / `#A8FFF4` specular edge.
  - Netherite head: `#1B191C` outline, `#3A363B` / `#4D484F` / `#6E6870` highlight + `#5A4A44` warm iron-scrap accent.
- **Enchantment Glint:** If an item is enchanted, do NOT add a fuzzy CSS glow (`box-shadow` / `drop-shadow`)! Use a subtle stepped diagonal pixel shimmer (`#A855FF` at low opacity clipped tightly to the `16×16` item square) + `#55FFFF` aqua item title in the tooltip.

---

## 5. Procedural Canvas / SVG Block Textures (Backgrounds)

When creating subtle pixel-noise stone or deepslate textures for framing bars or
dimmed backgrounds:
- Generate an explicit `16×16` tiled data-URI SVG or `<canvas>` pattern with
  `image-rendering: pixelated` and `background-size: calc(var(--px) * 16) calc(var(--px) * 16)`.
- Keep dark backdrop noise luminance variation subtle (`±4%` brightness around
  `#1E1E1F`–`#28282A`) so it adds unmistakable stone tactility without ever
  reducing text readability (`SLOP-08`).
