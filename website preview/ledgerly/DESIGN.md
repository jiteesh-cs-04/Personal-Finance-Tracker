---
name: Ledgerly
colors:
  surface: '#f8f9ff'
  surface-dim: '#cbdbf5'
  surface-bright: '#f8f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#eff4ff'
  surface-container: '#e5eeff'
  surface-container-high: '#dce9ff'
  surface-container-highest: '#d3e4fe'
  on-surface: '#0b1c30'
  on-surface-variant: '#3e4947'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
  outline: '#6e7977'
  outline-variant: '#bdc9c6'
  surface-tint: '#006a63'
  primary: '#005c55'
  on-primary: '#ffffff'
  primary-container: '#0f766e'
  on-primary-container: '#a3faef'
  inverse-primary: '#80d5cb'
  secondary: '#0058be'
  on-secondary: '#ffffff'
  secondary-container: '#2170e4'
  on-secondary-container: '#fefcff'
  tertiary: '#005e3f'
  on-tertiary: '#ffffff'
  tertiary-container: '#007952'
  on-tertiary-container: '#99ffcd'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#9cf2e8'
  primary-fixed-dim: '#80d5cb'
  on-primary-fixed: '#00201d'
  on-primary-fixed-variant: '#00504a'
  secondary-fixed: '#d8e2ff'
  secondary-fixed-dim: '#adc6ff'
  on-secondary-fixed: '#001a42'
  on-secondary-fixed-variant: '#004395'
  tertiary-fixed: '#6ffbbe'
  tertiary-fixed-dim: '#4edea3'
  on-tertiary-fixed: '#002113'
  on-tertiary-fixed-variant: '#005236'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  headline-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-lg-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '700'
    lineHeight: 32px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.015em
  headline-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 26px
    letterSpacing: -0.01em
  title-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '600'
    lineHeight: 24px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  body-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
  label-lg:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.02em
  label-sm:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.04em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  gutter: 1.5rem
  margin: 2rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 1rem
  space-lg: 1.5rem
  space-xl: 2rem
---

## Brand & Style

This design system establishes a calm, high-clarity personal finance tracker built for everyday financial awareness. The target audience consists of individuals who want an unobstructed, trustworthy view of their cash flow, budgets, and account balances without the visual noise of gamified fintech apps or the density of enterprise accounting software.

The UI evokes a sense of quiet control, precision, and transparency. It pairs **Minimalism** with **Corporate / Modern** structure: generous whitespace, crisp 1px structural borders, and strict typographic alignment. Decorative gradients, heavy drop shadows, and illustrative clutter are intentionally omitted so that financial figures, transaction rows, and budget thresholds remain immediately scannable.

## Colors

The palette is anchored in a crisp, light-mode neutral hierarchy that maximizes legibility for dense numerical data:

- **Canvas & Surfaces:** Use `#F8FAFC` (Slate 50) for the primary application background and `#FFFFFF` for elevated cards, modals, and data containers. Subtle `#E2E8F0` (Slate 200) 1px borders define boundaries without heavy shadows.
- **Ink & Neutrals:** Use `#0F172A` (Slate 900) for primary text, headings, and all financial figures. Use `#64748B` (Slate 500) for secondary labels, table headers, and metadata.
- **Primary Brand Accent:** Deep emerald/teal (`#0F766E`) drives primary actions (e.g., "Add Transaction", active navigation states) and represents positive, within-budget states.
- **Semantic Financial States:**
  - **Income / Within Budget:** `#10B981` (Emerald 500) for positive cash flow indicators and healthy budget progress.
  - **Near-Limit Warning:** `#F59E0B` (Amber 500) when spending approaches 80–99% of a category limit.
  - **Expense / Over-Budget:** `#EF4444` (Rose 500) for outflows, negative deltas, and exceeded budget alerts.
  - **Transfers:** `#3B82F6` (Slate-Blue 500) to distinguish internal account transfers from income or expenses.

Apply semantic colors sparingly—primarily to status badges, progress bars, and transaction amount prefixes—so the overall interface remains calm and neutral.

## Typography

**Plus Jakarta Sans** is used for page titles, section headers, and hero net-worth figures, bringing a clean, contemporary geometric warmth. **Inter** is used for all body copy, table cells, form labels, and metadata, ensuring maximum legibility at small sizes.

**Strict Tabular Numerals:** Every financial figure, currency amount, percentage, and date in tables or summary cards must enforce `font-variant-numeric: tabular-nums` so columns of numbers align vertically without jitter.

On mobile viewports (`< 768px`), large display figures scale down using `headline-lg-mobile` (24px) to prevent horizontal overflow on narrow screens.

## Layout & Spacing

The application uses a **12-column fluid grid** with a maximum content container width of `1280px`, centered on desktop viewports.

- **Desktop (`>= 1024px`):** 12-column grid with `24px` (`1.5rem`) gutters and `32px` (`2rem`) outer margins. A persistent left navigation rail (`240px` fixed width) sits beside the fluid main content area. Summary KPI cards typically span 3 or 4 columns; primary cash-flow charts and transaction tables span 8 or 12 columns.
- **Tablet (`768px – 1023px`):** 8-column grid with `20px` gutters and `24px` outer margins. The navigation rail collapses into a compact top bar or slide-over drawer. KPI cards reflow into a 2x2 grid.
- **Mobile (`< 768px`):** 4-column grid with `16px` gutters and `16px` outer margins. All multi-column cards stack vertically into a single-column feed.

Internal card padding consistently uses `space-lg` (`1.5rem`) on desktop and `space-md` (`1rem`) on mobile.

## Elevation & Depth

Hierarchy is communicated through **low-contrast outlines** and **tonal surface separation** rather than heavy drop shadows:

- **Base Canvas:** `#F8FAFC` (Slate 50) forms the recessed background plane.
- **Elevated Cards & Containers:** Pure white (`#FFFFFF`) surfaces sit above the canvas, bounded by a crisp `1px solid #E2E8F0` (Slate 200) border.
- **Interactive & Floating Elements:** Dropdown menus, date pickers, and modals use `#FFFFFF` with a `1px solid #E2E8F0` border paired with a subtle, diffused ambient shadow (`0 4px 12px rgba(15, 23, 42, 0.06)`) to clearly separate them from underlying financial tables.

## Shapes

A **Rounded** (`0.5rem` / `8px` base) shape language softens the precision of financial data without feeling overly playful:

- **Buttons, Inputs, & Badges:** `0.5rem` (`8px`) border radius.
- **Cards & Data Containers (`rounded-lg`):** `1rem` (`16px`) border radius for dashboard cards and summary panels.
- **Modals & Drawers (`rounded-xl`):** `1.5rem` (`24px`) border radius for focused overlay dialogs.
- **Progress Bars & Pills:** Full pill rounding (`9999px`) for budget progress tracks and category status tags.

## Components

- **Buttons:**
  - *Primary:* Solid `#0F766E` background, `#FFFFFF` text, `8px` radius, `14px` Inter Medium. Hover darkens to `#115E59`.
  - *Secondary:* `#FFFFFF` background, `1px solid #E2E8F0` border, `#0F172A` text. Hover shifts background to `#F8FAFC`.
  - *Ghost / Icon:* Transparent background, `#64748B` icon/text, `#F1F5F9` hover fill.
- **Cards:** Pure white (`#FFFFFF`), `1px solid #E2E8F0` border, `16px` radius, `24px` internal padding. Card headers pair a `title-md` label on the left with a subtle timeframe selector or action link on the right.
- **Transaction Lists & Tables:** Clean horizontal dividers (`1px solid #F1F5F9`) between rows. Left-aligned merchant/category with a subtle icon container; right-aligned tabular-numeral amounts colored semantically (`#10B981` with `+` prefix for income, `#0F172A` for expenses, `#3B82F6` for transfers).
- **Budget Progress Bars:** `8px` height pill track in `#F1F5F9` with a filled inner bar colored by threshold: `#0F766E` / `#10B981` (under 80%), `#F59E0B` (80–99%), and `#EF4444` (100%+).
- **Chips & Status Badges:** `6px`–`8px` radius, `label-md` typography, tinted 10% opacity semantic backgrounds (e.g., `#ECFDF5` with `#0F766E` text for "On Track"; `#FEF2F2` with `#EF4444` text for "Over Budget").
- **Input Fields:** `#FFFFFF` background, `1px solid #E2E8F0` border, `8px` radius, `40px` height. Focus state applies a `2px` `#0F766E` ring. Currency inputs include a fixed `#64748B` currency symbol prefix.
- **Checkboxes & Radio Buttons:** `1px solid #CBD5E1` border, `4px` radius for checkboxes. Checked state fills with `#0F766E` and a crisp white checkmark.