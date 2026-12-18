# Platform-Specific Minecraft Anti-Slop Guides

Apply the universal 24-rule banlist across ALL Minecraft UI targets, plus the
platform-specific rules below.

---

## 1. Web UI (HTML / CSS / React / Next.js / Tailwind)

### Tailwind CSS Trap Warning
Tailwind's defaults actively push LLMs toward AI slop (`rounded-lg`, `shadow-md`,
`backdrop-blur`, `bg-slate-900`, `text-emerald-400`, `transition-all`). When
using Tailwind for a Minecraft interface:
- Explicitly set `rounded-none` on every component or override `borderRadius: { DEFAULT: '0px' }` in `tailwind.config`.
- Replace `shadow-*` with arbitrary hard pixel shadows:
  `shadow-[inset_0_2px_0_#6CC349,inset_0_-4px_0_#1D4D13]`.
- Never use `backdrop-blur-*` or `bg-gradient-to-*` on interactive chrome.
- Never use `hover:-translate-y-1` or `hover:scale-105`. Use `active:translate-y-[4px]`
  for Ore UI buttons!
- Enforce `[image-rendering:pixelated]` on every sprite `<img>` and `<canvas>`.

### Stepped-Corner Utility (No `border-radius`)
For Classic Java containers and vanilla tooltips, use `clip-path: polygon(...)`
stepped by `var(--px)` (with an inner wrapper for the `1×--px` border) or CSS
pixel-stepped `box-shadow` borders so corners are authentically notched by 1
pixel without any anti-aliased curve.

### Accessibility & Keyboard Craft
Minecraft players rely heavily on keyboards:
- Support visible `outline: var(--px) solid #FFFFFF; outline-offset: var(--px);`
  on `:focus-visible`.
- Support `1`–`9` hotbar selection shortcuts when rendering an interactive hotbar.
- Support `Enter` / `Escape` in console prompts and modal screens.

---

## 2. Minecraft Java Edition Mod GUIs (Fabric / NeoForge / Forge)

When writing `Screen` or `AbstractContainerScreen<T>` subclasses in Java
(1.20.2+ / 1.21.x):

1. **Anchor Everything to `leftPos` & `topPos` (`SLOP-23`):**
   - Never draw slots, labels, or widgets at hardcoded screen pixels like `(120, 45)`.
   - Compute `int x = this.leftPos + relX; int y = this.topPos + relY;`.
2. **Use `blitSprite` + `.mcmeta` 9-Slice Scaling (1.20.2+):**
   - Put scalable widgets in `assets/<modid>/textures/gui/sprites/<name>.png`
     with a companion `<name>.png.mcmeta`:
     ```json
     {
       "gui": {
         "scaling": {
           "type": "nine_slice",
           "width": 200,
           "height": 20,
           "border": { "left": 3, "top": 3, "right": 3, "bottom": 3 }
         }
       }
     }
     ```
   - Never stretch a raw `256×256` PNG with `blit()` across variable widths.
3. **Container Title Shadow Rule (`SLOP-14`):**
   - On `#C6C6C6` Classic container panels, draw labels with `dropShadow = false`:
     ```java
     guiGraphics.drawString(this.font, this.title, this.titleLabelX, this.titleLabelY, 0x404040, false);
     ```
4. **Canonical Slot Grid Math (`SLOP-18`):**
   - Standard `176×166` container: main inventory starts at `(8, 84)` with `18px`
     pitch (`9×3`), hotbar starts at `(8, 142)` (`4px` gap below row 3: `84 + 3*18 + 4 = 142`).
5. **Scissor Clipping & Tooltip Order:**
   - Wrap scrollable lists with `guiGraphics.enableScissor(left, top, right, bottom)`
     and `guiGraphics.disableScissor()`.
   - Always call `this.renderTooltip(guiGraphics, mouseX, mouseY)` LAST in
     `render()` so tooltips render above items and widgets.

---

## 3. Minecraft Bedrock Edition JSON UI (`ui/*.json`)

When authoring Bedrock Resource Pack UI or Ore UI-style screens:

1. **Exact `nine_slice_size` Vectors (`SLOP-24`):**
   - Measure the exact non-stretching corner width/height in pixels on the source
     PNG and set `"nine_slice_size": [left, top, right, bottom]`.
   - Off-by-1 stretches corner notches or bevel lips into ugly smears!
   - Always pair a `.png` UI sprite with a companion `.json` metadata file when
     reused across panels (`"nineslice_size": [4, 4, 4, 4]`, `"base_size": [16, 16]`).
2. **Responsive Sizing (Touch + Gamepad + PC):**
   - Never hardcode absolute screen coordinates like `"size": [800, 500]`.
   - Use relative layout sizing: `"size": ["100%", "100%c"]`, `"fill"`, and
     `"anchor_from"` / `"anchor_to"` pairs.
3. **Focus & Controller Parity:**
   - Every interactive button must inherit from `common_buttons.light_text_button`
     or define explicit `$default_button_texture`, `$hover_button_texture`,
     `$pressed_button_texture`, and `"focus_enabled": true`.
4. **Texture Tiling vs. Stretching:**
   - Set `"tiled": true` ONLY for repeatable stone/dirt textures; set
     `"tiled": false` for flat Ore UI panels so borders never tile into the core.
