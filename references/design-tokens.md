# Minecraft UI Design Tokens (Classic Java + Ore UI + Vanilla Formatting)

Use these exact verified Mojang color values, bevel formulas, and pixel grid
ratios. Do NOT substitute generic Tailwind colors (`#0F172A`, `#22C55E`,
`#A855F7`).

---

## 1. Master Pixel Unit (`--px`)

Lock ONE integer pixel multiplier per screen so every bevel, outline, sprite,
and spacing gap stays strictly pixel-aligned (ZERO mixels):

```css
:root {
  /* Master Pixel Scale — matches Minecraft GUI Scale 2x */
  --px: 2px;

  /* Derived Canonical Dimensions */
  --slot-size: calc(var(--px) * 18);     /* 36px at 2x (1px bevel + 16px item + 1px bevel) */
  --item-size: calc(var(--px) * 16);     /* 32px at 2x */
  --hotbar-gap: calc(var(--px) * 4);     /* 8px at 2x between 3x9 inv & 1x9 hotbar */
  --btn-height-classic: calc(var(--px) * 20); /* 40px at 2x */
  --btn-lip: calc(var(--px) * 2);        /* 4px tactile Ore UI 3D extrusion */
}
```

---

## 2. Mode 1: Classic Java Edition GUI Tokens

Exact colors from `assets/minecraft/textures/gui/container/` and `sprites/widget/`:

| Token | Hex | Role |
| :--- | :--- | :--- |
| `--mc-frame-outline` | `#000000` | Outer `1×--px` stepped-corner frame border |
| `--mc-panel-fill` | `#C6C6C6` | Container panel background fill |
| `--mc-panel-hi` | `#FFFFFF` | Raised panel Top & Left `2×--px` highlight |
| `--mc-panel-lo` | `#555555` | Raised panel Bottom & Right `2×--px` shadow |
| `--mc-panel-title` | `#404040` | Container title text (**NO text-shadow!**) |
| `--mc-slot-fill` | `#8B8B8B` | Recessed `16×16` inner slot fill |
| `--mc-slot-shadow` | `#373737` | Recessed slot Top & Left `1×--px` bevel (DARK) |
| `--mc-slot-hi` | `#FFFFFF` | Recessed slot Bottom & Right `1×--px` bevel (LIGHT) |
| `--mc-slot-hover` | `rgba(255, 255, 255, 0.50)` | Instant slot hover fill (`#80FFFFFF`) |
| `--mc-btn-stone` | `#6F6F6F` | Stone button base surface |
| `--mc-btn-stone-hi` | `#A8A8A8` | Stone button Top/Left `1×--px` highlight |
| `--mc-btn-stone-lo` | `#4A4A4A` | Stone button Bottom `2×--px` / Right `1×--px` shadow |
| `--mc-btn-text` | `#E0E0E0` | Default stone button label (shadow `#383838`) |
| `--mc-btn-text-hover` | `#FFFFA0` | Hover stone button label (shadow `#3F3F28`) |
| `--mc-btn-text-disabled` | `#A0A0A0` | Disabled stone button label (shadow `#282828`) |
| `--mc-tooltip-bg` | `rgba(16, 0, 16, 0.94)` | Item tooltip fill (`#F0100010`) |
| `--mc-tooltip-border-top` | `rgba(80, 0, 255, 0.31)` | Tooltip `1×--px` inner border top (`#505000FF`) |
| `--mc-tooltip-border-bot` | `rgba(40, 0, 127, 0.31)` | Tooltip `1×--px` inner border bottom (`#5028007F`) |

### Classic Slot Corner Detail
In vanilla `inventory.png`, the Top-Right and Bottom-Left corner pixels of an
`18×18` slot are **`#8B8B8B`** (the fill color), NOT `#373737` or `#FFFFFF`!
You can emulate this cleanly in CSS using multi-layer inset shadows or
`background-image` linear pixel stops without anti-aliasing.

---

## 3. Mode 2: Modern Mojang Ore UI Tokens

Exact palette modeled after Mojang's Bedrock Ore UI & Minecraft Launcher:

### Surfaces & Chrome
| Token | Hex | Role |
| :--- | :--- | :--- |
| `--ore-void` | `#171718` | Deepest viewport canvas / recessed well |
| `--ore-border` | `#1E1E1F` | Universal crisp `2px` outer border & structural divider |
| `--ore-topbar` | `#262627` | Top navigation bar / header bar |
| `--ore-panel` | `#313233` | Primary card / pane surface |
| `--ore-panel-alt` | `#3B3C3E` | Elevated inner sub-panel / hover row |
| `--ore-panel-light` | `#48494A` | Raised tab / chrome bar / secondary control |
| `--ore-panel-hi` | `#5A5B5E` | Subtle top `1×--px` edge highlight on dark raised surfaces |
| `--ore-text` | `#FFFFFF` | Primary text (shadow `#3F3F3F` on buttons/headers) |
| `--ore-text-muted` | `#B1B2B5` | Secondary metadata & labels |
| `--ore-text-dim` | `#7E8085` | Timestamps, IDs, disabled states |
| `--ore-focus` | `#FFFFFF` | Crisp `2px` keyboard focus ring (offset `2px` outside `#1E1E1F`) |

### Tactile 3D Extruded Buttons (Ore UI)
Every Ore UI button has 4 layers: **outer border**, **top/left bright bevel**,
**face fill**, and **bottom 3D extruded lip** that physically collapses to `0px`
on `:active`:

| Variant | Face | Hover Face | Top Highlight | Bottom 3D Lip | Text |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Primary (Mojang Green)** | `#3C8527` | `#479B2F` | `#6CC349` | `#1D4D13` | `#FFFFFF` (`#15300D` shadow) |
| **Secondary (Iron Stone)** | `#D0D1D4` | `#E4E5E7` | `#FFFFFF` | `#58585A` | `#1E1E1F` (no shadow) |
| **Neutral Dark (Deepslate)** | `#48494A` | `#585A5D` | `#6B6D70` | `#262627` | `#FFFFFF` (`#1E1E1F` shadow) |
| **Danger (Redstone)** | `#C33636` | `#D84343` | `#EC6A6A` | `#6E1B1B` | `#FFFFFF` (`#3B0E0E` shadow) |

```css
/* ✅ Canonical Ore UI Push-Down Tactile Button */
.ore-btn {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: calc(var(--px) * 4);
  padding: calc(var(--px) * 4) calc(var(--px) * 7) calc(var(--px) * 6);
  border: var(--px) solid #1E1E1F;
  border-radius: 0;
  background: #3C8527;
  color: #FFFFFF;
  text-shadow: var(--px) var(--px) 0 #15300D;
  box-shadow:
    inset 0 var(--px) 0 #6CC349,
    inset var(--px) 0 0 #52A535,
    inset calc(var(--px) * -1) 0 0 #2A641C,
    inset 0 calc(var(--px) * -2) 0 #1D4D13;
  cursor: pointer;
  user-select: none;
  transition: none; /* Snappy Mojang feel */
}

.ore-btn:hover:not(:disabled) {
  background: #479B2F;
  outline: var(--px) solid #FFFFFF;
  outline-offset: 0;
}

.ore-btn:active:not(:disabled) {
  padding-top: calc(var(--px) * 6);
  padding-bottom: calc(var(--px) * 4);
  box-shadow:
    inset 0 var(--px) 0 #2A641C,
    inset var(--px) 0 0 #2A641C,
    inset calc(var(--px) * -1) 0 0 #52A535,
    inset 0 calc(var(--px) * -1) 0 #6CC349;
}
```

---

## 4. Official Vanilla `§` Color & Quarter-Brightness Shadow LUT

In Minecraft Java Edition, text shadow color is computed per RGB channel as
`channel >> 2` (`Math.floor(channel / 4)`):

| Code | Name | Foreground | Shadow (`c >> 2`) | Semantic Use |
| :--- | :--- | :--- | :--- | :--- |
| `§0` | Black | `#000000` | `#000000` | Sign / book ink |
| `§1` | Dark Blue | `#0000AA` | `#00002A` | Rare accent |
| `§2` | Dark Green | `#00AA00` | `#002A00` | Positive console / world log |
| `§3` | Dark Aqua | `#00AAAA` | `#002A2A` | System namespaces |
| `§4` | Dark Red | `#AA0000` | `#2A0000` | Critical errors / deaths |
| `§5` | Dark Purple | `#AA00AA` | `#2A002A` | Lore italics |
| `§6` | Gold | `#FFAA00` | `#3F2A00` | Admin / Advancements / Warnings |
| `§7` | Gray | `#AAAAAA` | `#2A2A2A` | Enchantments / subtitles / chat metadata |
| `§8` | Dark Gray | `#555555` | `#151515` | `minecraft:` item IDs, NBT counts |
| `§9` | Blue | `#5555FF` | `#15153F` | Positive attribute modifiers (`+8 Attack Damage`) |
| `§a` | Green | `#55FF55` | `#153F15` | Online / Healthy TPS / XP gain / Equipped stats |
| `§b` | Aqua | `#55FFFF` | `#153F3F` | Rare items / Coordinates / Enchanted items |
| `§c` | Red | `#FF5555` | `#3F1515` | Offline / Low durability / Error / Curse |
| `§d` | Light Purple | `#FF55FF` | `#3F153F` | Epic items (Nether Star, Mace, Dragon Egg) |
| `§e` | Yellow | `#FFFF55` | `#3F3F15` | Uncommon items / Join messages / Splash text |
| `§f` | White | `#FFFFFF` | `#3F3F3F` | Common items / Standard chat / Primary HUD |

---

## 5. HUD Vital & Status Colors

| Element | Hex Values |
| :--- | :--- |
| **Heart Outline / Interior** | Outline `#000000`, Empty `#2B1414`, Core `#FF1313`, Shade `#B80000`, Highlight `#FF9B9B`, Specular Glint `#FFFFFF` |
| **Armor Chestplate** | Outline `#000000`, Empty `#2C2C2C`, Plate `#D8D8D8`, Shade `#8C8C8C`, Highlight `#FFFFFF` |
| **Hunger Shank** | Outline `#000000`, Empty `#2E2018`, Meat `#C87A40`, Deep `#8E4A24`, Bone `#E8DAC0` |
| **XP Bar** | Border `#000000`, Track `#24341C`, Fill Top `#A8FF5E`, Fill Core `#80FF20`, Fill Low `#44A810`, Level Numeral `#80FF20` with 4-way `#000000` outline |
| **Durability Bar** | Track `#000000` (`13×2` px), High `#00FF00`, Mid `#FFCC00`, Low `#FF2A2A` (`13×1` top row) |
| **Ping Meter (5-bar)** | Active `#00FF21` (with `#008811` shadow), Inactive `#383838` |
