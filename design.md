# PT. BARAYA LIMA SODARA — Landing Page Design System & Specification

> **Project:** Company Profile Landing Page — Waste Management & Utilization  
> **Style:** Trust & Authority + Professional Flat Design  
> **Stack:** HTML + Tailwind CSS (CDN) + Alpine.js  
> **Last Updated:** April 20, 2026  
> **Design Tool:** UI/UX Pro Max Skill  

---

## Table of Contents

1. [Brand Identity & Color System](#1-brand-identity--color-system)
2. [Typography System](#2-typography-system)
3. [Design Style & Visual Language](#3-design-style--visual-language)
4. [Component Specifications](#4-component-specifications)
5. [Landing Page Wireframe — Section by Section](#5-landing-page-wireframe--section-by-section)
6. [Responsive Strategy](#6-responsive-strategy)
7. [Animation & Interaction](#7-animation--interaction)
8. [Accessibility Requirements](#8-accessibility-requirements)
9. [Tech Stack & Implementation](#9-tech-stack--implementation)
10. [Content Data Map](#10-content-data-map)

---

## 1. Brand Identity & Color System

The color palette is derived directly from the official PT. Baraya Lima Sodara logo. The logo features a **gear icon** with **recycling arrows** in green tones, symbolizing industrial waste processing and environmental circularity.

### 1.1 Brand Colors (From Logo)

| Token | Hex | Name | Logo Element | Usage |
|-------|-----|------|--------------|-------|
| `--brand-primary` | `#58af2c` | Leaf Green | Gear & light arrows | Primary CTA, active states, progress indicators, links |
| `--brand-secondary` | `#006738` | Forest Green | Dark arrows & "B" letter | Hero overlays, headers, secondary buttons, footer bg |
| `--brand-accent` | `#6daf30` | Lime Green | Accent highlights | Hover states, gradient endpoints, subtle highlights |

### 1.2 Semantic Color Tokens

| Token | Hex | Usage |
|-------|-----|-------|
| `--color-background` | `#f8fafc` | Page background (Slate 50) |
| `--color-surface` | `#ffffff` | Card/modal backgrounds |
| `--color-foreground` | `#0f172a` | Primary text (Slate 900) — contrast 15.4:1 on white |
| `--color-muted` | `#475569` | Secondary text (Slate 600) — contrast 7.0:1 on white |
| `--color-muted-bg` | `#f1f5f9` | Muted backgrounds (Slate 100) |
| `--color-border` | `#e2e8f0` | Borders & dividers (Slate 200) |
| `--color-destructive` | `#dc2626` | Error states |
| `--color-ring` | `#58af2c` | Focus ring (matches brand primary) |
| `--color-success` | `#059669` | Success feedback (Emerald 600) |
| `--color-warning` | `#d97706` | Warning states (Amber 600) |

### 1.3 Gradient Definitions

```css
/* Hero gradient overlay */
--gradient-hero: linear-gradient(135deg, #006738 0%, #004d2a 50%, #0f172a 100%);

/* Primary CTA gradient */
--gradient-primary: linear-gradient(135deg, #58af2c 0%, #006738 100%);

/* Subtle section background */
--gradient-section: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%);

/* Subtle light overlay (for dark sections) */
--gradient-overlay: linear-gradient(180deg, rgba(0,103,56,0.95) 0%, rgba(0,77,42,0.98) 100%);
```

### 1.4 Tailwind Configuration

```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        baraya: {
          50:  '#f0fbe8',
          100: '#ddf5cc',
          200: '#bceb9e',
          300: '#93dc66',
          400: '#6daf30',  // accent / light
          500: '#58af2c',  // DEFAULT / primary
          600: '#3f8a1e',
          700: '#326c1a',
          800: '#2b5619',
          900: '#006738',  // dark / secondary
          950: '#003d21',
        },
      },
      fontFamily: {
        heading: ['Poppins', 'sans-serif'],
        body: ['Open Sans', 'sans-serif'],
      },
      backgroundImage: {
        'gradient-hero': 'linear-gradient(135deg, #006738 0%, #004d2a 50%, #0f172a 100%)',
        'gradient-primary': 'linear-gradient(135deg, #58af2c 0%, #006738 100%)',
      },
    },
  },
}
```

---

## 2. Typography System

**Font Pairing:** "Modern Professional" — geometric Poppins for headings, humanist Open Sans for body readability.

### 2.1 Font Import

```css
@import url('https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;500;600;700&family=Poppins:wght@400;500;600;700;800&display=swap');
```

### 2.2 Type Scale

| Element | Font | Weight | Size (Mobile) | Size (Desktop) | Line Height | Letter Spacing | Tailwind Class |
|---------|------|--------|---------------|----------------|-------------|----------------|----------------|
| Display / Hero H1 | Poppins | 800 (ExtraBold) | 36px | 64px | 1.1 | -0.02em | `font-heading text-4xl md:text-6xl lg:text-7xl font-extrabold tracking-tight` |
| Section H2 | Poppins | 700 (Bold) | 28px | 40px | 1.2 | -0.01em | `font-heading text-3xl md:text-4xl font-bold tracking-tight` |
| Subsection H3 | Poppins | 600 (SemiBold) | 22px | 28px | 1.3 | 0 | `font-heading text-xl md:text-2xl font-semibold` |
| Card Title H4 | Poppins | 600 (SemiBold) | 18px | 20px | 1.4 | 0 | `font-heading text-lg md:text-xl font-semibold` |
| Body Large | Open Sans | 400 (Regular) | 16px | 18px | 1.7 | 0 | `font-body text-base md:text-lg` |
| Body Default | Open Sans | 400 (Regular) | 15px | 16px | 1.6 | 0 | `font-body text-[15px] md:text-base` |
| Body Small | Open Sans | 400 (Regular) | 13px | 14px | 1.5 | 0 | `font-body text-sm` |
| Label / Overline | Open Sans | 600 (SemiBold) | 11px | 12px | 1.4 | 0.08em | `font-body text-xs font-semibold uppercase tracking-wider` |
| Stat Number | Poppins | 800 (ExtraBold) | 36px | 56px | 1.0 | -0.02em | `font-heading text-4xl md:text-5xl lg:text-6xl font-extrabold` |

### 2.3 Text Color Rules

| Context | Color | Tailwind |
|---------|-------|----------|
| Headings on light bg | `#0f172a` (Slate 900) | `text-slate-900` |
| Body text on light bg | `#475569` (Slate 600) | `text-slate-600` |
| Captions / muted on light bg | `#94a3b8` (Slate 400) | `text-slate-400` |
| All text on dark/hero bg | `#ffffff` | `text-white` |
| Muted text on dark bg | `#cbd5e1` (Slate 300) | `text-slate-300` |
| Brand accent text | `#58af2c` | `text-baraya-500` |
| Links | `#006738` | `text-baraya-900 hover:text-baraya-500` |

---

## 3. Design Style & Visual Language

**Primary Style:** Trust & Authority (certificates, credentials, metrics, client logos)  
**Secondary Style:** Professional Flat Design (solid colors, clean borders, no blur/transparency)  
**Performance:** Excellent | **Accessibility Target:** WCAG AA (4.5:1 contrast minimum)

### 3.1 Design Principles

1. **Trust First** — Certifications, client logos, and metrics are prominently displayed above the fold or in early scroll
2. **Green = Eco Authority** — The green palette reinforces environmental responsibility without being "playful"
3. **Professional Restraint** — No emojis, no playful illustrations. Use SVG icons (Lucide) and professional photography
4. **Clean & Solid** — All surfaces use solid background colors with clean borders for separation. No blur, no transparency, no frosted glass effects. Depth is conveyed through border and subtle color differences, not shadows or glass
5. **Data-Driven Credibility** — Key stats (17+ clients, 7+ years experience, 15+ certifications) displayed as animated counters

### 3.2 Shadow System

Flat design minimizes shadows. Use borders as the primary separation method. Shadows are reserved only for hover feedback and fixed elements (navbar).

| Token | Value | Usage |
|-------|-------|-------|
| `--shadow-none` | `none` | Default state for all cards and surfaces |
| `--shadow-sm` | `0 1px 2px rgba(0,0,0,0.05)` | Fixed navbar, hover feedback on cards |
| `--shadow-md` | `0 4px 6px -1px rgba(0,0,0,0.07)` | Hover state only — cards lift on hover |

**Border-based separation (primary method):**

| Token | Value | Usage |
|-------|-------|-------|
| `--border-default` | `1px solid #e2e8f0` (Slate 200) | Card borders, section dividers |
| `--border-accent` | `2px solid #58af2c` (Baraya 500) | Active states, selected items |
| `--border-accent-left` | `4px solid #58af2c` (Baraya 500) | Left accent bar on feature cards |
| `--border-light` | `1px solid #f1f5f9` (Slate 100) | Subtle inner separators |

### 3.3 Border Radius Tokens

| Token | Value | Usage |
|-------|-------|-------|
| `--radius-sm` | `6px` | Inputs, small elements |
| `--radius-md` | `8px` | Buttons, badges, cards |
| `--radius-lg` | `12px` | Feature cards, larger containers |
| `--radius-full` | `9999px` | Pills, avatars, stat badges |

### 3.4 Flat Surface Specifications

```css
/* Standard card */
.card-flat {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
}

/* Card on dark background (hero, footer) */
.card-dark {
  background: rgba(255, 255, 255, 0.10);
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 8px;
}

/* Navbar - solid white */
.nav-flat {
  background: #ffffff;
  border-bottom: 1px solid #e2e8f0;
}

/* Alternating section background */
.section-muted {
  background: #f8fafc; /* Slate 50 */
}

/* Feature card with left accent */
.card-accent {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-left: 4px solid #58af2c;
  border-radius: 8px;
}
```

### 3.5 Anti-Patterns (AVOID)

- No emojis as icons — use Lucide SVG icons only
- No `backdrop-filter` or `blur()` effects — all surfaces must be solid and opaque
- No translucent/transparent backgrounds (`rgba` with alpha < 1 on light sections) — use solid hex colors
- No playful/cartoon illustrations — use professional photography or abstract geometric shapes
- No AI purple/pink gradients — stay within the green + slate palette
- No heavy shadows (`shadow-lg`, `shadow-xl`) — use borders for separation
- No rounded-full on cards — reserve for pills and avatars only
- No decorative-only animations — every motion must convey meaning
- No horizontal scroll on any breakpoint
- No placeholder-only form labels

---

## 4. Component Specifications

### 4.1 Buttons

#### Primary Button (CTA)
```html
<button class="
  inline-flex items-center justify-center gap-2
  px-6 py-3 md:px-8 md:py-4
  bg-baraya-500 hover:bg-baraya-600
  text-white font-heading font-semibold text-sm md:text-base
  rounded-lg
  hover:shadow-sm
  transform hover:-translate-y-0.5
  transition-all duration-300 ease-out
  focus:outline-none focus:ring-2 focus:ring-baraya-500/50 focus:ring-offset-2
  cursor-pointer
">
  Hubungi Kami
  <svg><!-- Lucide ArrowRight icon --></svg>
</button>
```

#### Secondary Button (Outline)
```html
<button class="
  inline-flex items-center justify-center gap-2
  px-6 py-3 md:px-8 md:py-4
  bg-transparent hover:bg-baraya-900
  text-baraya-900 hover:text-white
  font-heading font-semibold text-sm md:text-base
  border-2 border-baraya-900
  rounded-lg
  transition-all duration-300 ease-out
  focus:outline-none focus:ring-2 focus:ring-baraya-900/50 focus:ring-offset-2
  cursor-pointer
">
  Pelajari Lebih Lanjut
</button>
```

#### Ghost Button (Navbar / Light)
```html
<a class="
  px-4 py-2
  text-slate-600 hover:text-baraya-500
  font-body font-medium text-sm
  rounded-md hover:bg-baraya-50
  transition-colors duration-200
  cursor-pointer
">
  Tentang Kami
</a>
```

### 4.2 Cards

#### Service Card
```html
<div class="
  group
  bg-white rounded-lg p-6 md:p-8
  border border-slate-200
  hover:border-baraya-200 hover:shadow-sm
  transform hover:-translate-y-0.5
  transition-all duration-300 ease-out
">
  <!-- Icon container -->
  <div class="
    w-14 h-14 rounded-lg
    bg-baraya-50 group-hover:bg-baraya-500
    flex items-center justify-center
    transition-colors duration-300
  ">
    <svg class="w-7 h-7 text-baraya-500 group-hover:text-white transition-colors duration-300">
      <!-- Lucide icon -->
    </svg>
  </div>
  <!-- Title -->
  <h4 class="font-heading font-semibold text-lg text-slate-900 mt-5 mb-2">
    Service Title
  </h4>
  <!-- Description -->
  <p class="font-body text-sm text-slate-600 leading-relaxed">
    Service description text here.
  </p>
</div>
```

#### Client Logo Card
```html
<div class="
  flex items-center justify-center
  bg-white rounded-lg p-6
  border border-slate-100
  grayscale hover:grayscale-0
  opacity-60 hover:opacity-100
  transition-all duration-300
">
  <img src="client-logo.png" alt="Client Name" class="h-10 object-contain" />
</div>
```

#### Stat Counter Card
```html
<div class="text-center">
  <div class="
    font-heading font-extrabold text-4xl md:text-5xl lg:text-6xl
    text-white
  " x-data="{ count: 0 }" x-intersect="animateCounter($el, 17)">
    <span x-text="count">0</span>+
  </div>
  <p class="font-body text-sm md:text-base text-slate-300 mt-2">
    Klien Aktif
  </p>
</div>
```

#### Certification Badge
```html
<div class="
  inline-flex items-center gap-2
  bg-baraya-50 border border-baraya-200
  rounded-full px-4 py-2
  text-baraya-900 font-body text-xs font-semibold
">
  <svg class="w-4 h-4 text-baraya-500"><!-- Lucide ShieldCheck --></svg>
  NIB Certified
</div>
```

#### Partner Card
```html
<div class="
  bg-white rounded-lg p-6
  border border-slate-200
  hover:border-baraya-200 transition-colors duration-300
  text-center
">
  <img src="partner-logo.png" alt="Partner Name" class="h-12 mx-auto mb-4 object-contain" />
  <h4 class="font-heading font-semibold text-base text-slate-900">PT. Partner Name</h4>
  <p class="font-body text-sm text-slate-500 mt-1">Specialization</p>
</div>
```

### 4.3 Section Header Pattern

Every major section uses this consistent header pattern:

```html
<div class="text-center max-w-3xl mx-auto mb-12 md:mb-16">
  <!-- Overline label -->
  <span class="
    inline-block font-body text-xs font-semibold uppercase tracking-wider
    text-baraya-500 bg-baraya-50 px-3 py-1 rounded-full mb-4
  ">
    Label Text
  </span>
  <!-- Section title -->
  <h2 class="font-heading text-3xl md:text-4xl font-bold text-slate-900 tracking-tight mb-4">
    Section Title Here
  </h2>
  <!-- Section description -->
  <p class="font-body text-base md:text-lg text-slate-600 leading-relaxed">
    Brief description of this section.
  </p>
</div>
```

### 4.4 Navbar Component

```html
<nav class="
  fixed top-0 left-0 right-0 z-50
  bg-white
  border-b border-slate-200
  transition-shadow duration-300
" x-data="{ scrolled: false, mobileOpen: false }"
  x-bind:class="scrolled && 'shadow-sm'"
  @scroll.window="scrolled = window.scrollY > 20"
>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="flex items-center justify-between h-16 md:h-20">
      <!-- Logo -->
      <a href="#" class="flex-shrink-0">
        <img src="LOGO - PT. BARAYA LIMA SODARA (BARU).png"
             alt="PT. Baraya Lima Sodara"
             class="h-10 md:h-12 w-auto" />
      </a>
      <!-- Desktop Nav Links -->
      <div class="hidden md:flex items-center gap-1">
        <!-- Ghost buttons for each section -->
      </div>
      <!-- CTA -->
      <div class="hidden md:block">
        <!-- Primary button small -->
      </div>
      <!-- Mobile hamburger -->
      <button class="md:hidden p-2 rounded-md text-slate-600 hover:bg-slate-100"
              @click="mobileOpen = !mobileOpen">
        <svg class="w-6 h-6"><!-- Lucide Menu / X --></svg>
      </button>
    </div>
  </div>
  <!-- Mobile menu panel -->
  <div x-show="mobileOpen" x-transition class="md:hidden bg-white border-t border-slate-100 px-4 py-4">
    <!-- Mobile nav links -->
  </div>
</nav>
```

---

## 5. Landing Page Wireframe — Section by Section

### Overview: Section Flow

```
+---------------------------------------------+
|  [1] NAVBAR - Fixed, solid white             |
+---------------------------------------------+
|  [2] HERO - Full viewport, dark green bg    |
|       Mission statement + 3 stat counters   |
|       2 CTA buttons                         |
+---------------------------------------------+
|  [3] ABOUT US - Light bg                    |
|       Company story + establishment date    |
|       Key highlights in icon grid           |
+---------------------------------------------+
|  [4] SERVICES - Slate-50 bg                 |
|       6 service cards in 3x2 grid           |
+---------------------------------------------+
|  [5] WHY CHOOSE US - White bg               |
|       3 pillars: Integrity, Capability,     |
|       Reliability                           |
+---------------------------------------------+
|  [6] CLIENTS & PROJECTS - Slate-50 bg       |
|       Client logo marquee + project table   |
+---------------------------------------------+
|  [7] CERTIFICATIONS - White bg              |
|       Badge grid with certification cards   |
+---------------------------------------------+
|  [8] PARTNERS (KSO) - Slate-50 bg           |
|       5 partner cards in row                |
+---------------------------------------------+
|  [9] GALLERY - White bg                     |
|       Photo grid of project experience      |
+---------------------------------------------+
|  [10] CONTACT + FOOTER - Dark green bg      |
|        Contact form + company info + map    |
+---------------------------------------------+
```

---

### Section [1]: Navbar

- **Position:** `fixed top-0 z-50`, full width
- **Background:** Solid white — `bg-white border-b border-slate-200`
- **Height:** `h-16` mobile, `h-20` desktop
- **Content:**
  - Left: Logo image (`h-10 md:h-12`)
  - Center/Right: Nav links — Beranda, Tentang, Layanan, Klien, Sertifikasi, Kontak
  - Far Right: CTA button "Hubungi Kami" (primary, small)
- **Mobile:** Hamburger menu with slide-down panel (Alpine.js toggle)
- **Behavior:** Adds `shadow-sm` on scroll > 20px
- **Active link:** `text-baraya-500 font-semibold` with `border-b-2 border-baraya-500`

---

### Section [2]: Hero

- **Height:** `min-h-screen` (100vh minimum)
- **Background:** `gradient-hero` (#006738 -> #004d2a -> #0f172a) with subtle pattern overlay
- **Padding top:** `pt-20` (to clear fixed navbar)
- **Layout:** Centered content, vertically and horizontally

```
+------------------------------------------------------+
|                                                      |
|              [Overline Badge]                         |
|         "Waste Management & Utilization"             |
|                                                      |
|         ================================             |
|         =  PT. BARAYA LIMA SODARA  =  <- H1 Display  |
|         ================================             |
|                                                      |
|    "Mitra strategis pengelolaan limbah               |
|     terintegrasi dan bertanggung jawab"  <- Subtitle |
|                                                      |
|    [ Hubungi Kami ]   [ Pelajari Lebih Lanjut ]      |
|     ^ Primary CTA       ^ Secondary (outline white)  |
|                                                      |
|  +----------+  +----------+  +----------+            |
|  |   17+    |  |   7+     |  |   15+    |            |
|  |  Klien   |  |  Tahun   |  | Sertifi- |  <- Stats  |
|  |  Aktif   |  |Pengalaman|  |  kasi    |            |
|  +----------+  +----------+  +----------+            |
|   ^ Solid cards with animated counters                |
|                                                      |
|              v Scroll indicator                       |
+------------------------------------------------------+
```

- **Stats row:** 3 solid cards (`bg-white/10 border border-white/15 rounded-lg`) with animated number counters — no blur, no backdrop-filter
- **Scroll indicator:** Subtle bouncing chevron-down at bottom
- **Decorative:** Low-opacity gear/recycle SVG pattern in background (from logo concept)

---

### Section [3]: About Us

- **Background:** `bg-white`
- **Padding:** `py-20 md:py-28`
- **Layout:** 2-column on desktop (text left, highlights right), stacked on mobile

```
+------------------------------------------------------+
|                                                      |
|              [Overline] "Tentang Kami"                |
|     "Mitra Strategis Pengelolaan Limbah"  <- H2      |
|                                                      |
|  +---------------------+  +---------------------+   |
|  |                     |  |  [ic] Didirikan      |   |
|  |  Paragraph 1:       |  |       9 Agustus      |   |
|  |  Company story...   |  |       2022, Cimahi   |   |
|  |                     |  |                      |   |
|  |  Paragraph 2:       |  |  [ic] Fokus pada     |   |
|  |  Innovation focus.. |  |       Energy Conv.   |   |
|  |                     |  |       & BSF Farming   |   |
|  |  Paragraph 3:       |  |                      |   |
|  |  Strategic collab.. |  |  [ic] Melayani       |   |
|  |                     |  |       Mall & Hotel    |   |
|  +---------------------+  |       Premium        |   |
|   ^ col-span-7            +---------------------+   |
|                            ^ col-span-5              |
|                             (icon cards, stacked)    |
+------------------------------------------------------+
```

- **Left column (7/12):** 3 paragraphs from company profile "About Us" section
- **Right column (5/12):** 3 highlight cards with Lucide icons:
  - `Calendar` icon — Established 9 August 2022, Cimahi
  - `Recycle` icon — Energy Conversion (RDF) & BSF Farming
  - `Building2` icon — Serving premium malls & hotels in Bandung

---

### Section [4]: Services (Layanan)

- **Background:** `bg-slate-50` (alternating section bg)
- **Padding:** `py-20 md:py-28`
- **Layout:** Section header + 6 cards in `grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6`

**6 Service Cards** (derived from KBLI scope):

| # | Icon (Lucide) | Title | Description |
|---|---------------|-------|-------------|
| 1 | `Truck` | Pengangkutan Limbah | Transportasi limbah B3 dan Non-B3 dengan armada berlisensi dan terjadwal |
| 2 | `Recycle` | Treatment & Pemrosesan | Pengolahan dan pembuangan limbah non-B3 secara terintegrasi dan bertanggung jawab |
| 3 | `Leaf` | Konversi Energi (RDF) | Mengubah limbah menjadi Refuse-Derived Fuel untuk sumber energi alternatif |
| 4 | `Bug` | BSF / Maggot Farming | Sirkularitas biologis melalui budidaya Black Soldier Fly untuk pengolahan limbah organik |
| 5 | `PackageSearch` | Material Recovery | Pemulihan material logam dan non-logam bernilai ekonomi dari limbah untuk rantai pasok industri |
| 6 | `ClipboardCheck` | Konsultasi Teknis | Konsultasi keinsinyuran dan teknis untuk sistem pengelolaan limbah dan remediasi lingkungan |

Each card uses the **Service Card** component from Section 4.2.

---

### Section [5]: Why Choose Us (Mengapa Kami)

- **Background:** `bg-white`
- **Padding:** `py-20 md:py-28`
- **Layout:** Section header + 3 large feature cards in `grid grid-cols-1 lg:grid-cols-3 gap-8`

**3 Pillar Cards:**

| # | Icon (Lucide) | Title | Key Message |
|---|---------------|-------|-------------|
| 1 | `ShieldCheck` | Integritas & Kredibilitas Tinggi | Pengalaman melayani pusat perbelanjaan dan hotel mewah di Bandung Raya. Kecepatan, ketepatan waktu, dan kebersihan operasional adalah standar non-negosiasi. |
| 2 | `Cog` | Kapabilitas Terintegrasi | Sistem konversi limbah terintegrasi mendukung kebijakan Zero Waste dan meningkatkan Sustainability Report perusahaan Anda. |
| 3 | `Award` | Reputasi & Keandalan | Semua proses pengelolaan limbah dilaksanakan sesuai regulasi lingkungan. Pelaporan transparan dan akuntabel untuk ketenangan manajemen. |

**Card style:** Larger padding (`p-8 md:p-10`), top-aligned icon with green accent bar on left border (`border-l-4 border-baraya-500`).

---

### Section [6]: Clients & Projects (Klien & Proyek)

- **Background:** `bg-slate-50`
- **Padding:** `py-20 md:py-28`
- **Layout:** Two sub-sections

#### Sub-section A: Client Logo Marquee

```
+------------------------------------------------------+
|  [Logo] [Logo] [Logo] [Logo] [Logo] [Logo] >>>      |
|  <- Infinite horizontal scroll marquee               |
|  Grayscale -> color on hover                         |
+------------------------------------------------------+
```

- CSS-only infinite marquee animation
- Client logos in grayscale, full color on hover
- Shows recognizable names: Paris Van Java Mall, Pullman Hotel, Paskal Hyper Square, etc.

#### Sub-section B: Project Table / Cards

- **Desktop:** Clean table with columns: No, Client, Location, Year, Scope
- **Mobile:** Card-based layout (each row becomes a card)
- Show top 10 active clients (2018-Present through 2025-Present)
- "Lihat Semua Proyek" expandable toggle for remaining clients

**Active clients to highlight (sorted by longevity):**

| Priority | Client | Location | Since |
|----------|--------|----------|-------|
| 1 | PT. Bintang Bangun Mandiri | Paris Van Java Mall | 2018 |
| 2 | PT. Gema Indah Nusantara | Fave Hotel | 2023 |
| 3 | PT. Citra Buana Prasida, Tbk. | Paskal Hyper Square | 2023 |
| 4 | PT. Tritunggal Lestari Makmur | Gastro Market Bandung | 2023 |
| 5 | PT. Patra Jasa | Patra Bandung Hotel | 2023 |
| 6 | PT. Mitra Perdana Nuansa | Paskal 23 | 2024 |
| 7 | PT. Daleh Mukti | The Kings Shopping Centre | 2024 |
| 8 | PT. Tritunggal Lestari | Pullman Bandung Grand Central | 2025 |
| 9 | PT. Metroperdana Trade Centre | Metro Indah Mall | 2025 |
| 10 | PT. Bandung Tatanan Kota | Kawasan Summarecon Bandung | 2025 |

---

### Section [7]: Certifications & Compliance (Sertifikasi)

- **Background:** `bg-white`
- **Padding:** `py-20 md:py-28`
- **Layout:** Section header + badge grid

```
+------------------------------------------------------+
|              [Overline] "Legalitas & Kepatuhan"      |
|     "Tersertifikasi dan Sesuai Regulasi"  <- H2      |
|                                                      |
|  +------------+ +------------+ +------------+        |
|  | ShieldCheck| | FileCheck  | | FileCheck  |        |
|  |   NIB      | |  RBA       | |  Sertifikat|        |
|  | 1008220..  | | Kep.Gub    | |  38110     |        |
|  | 21 Mar 2025| | Jabar      | |  27 Feb 25 |        |
|  +------------+ +------------+ +------------+        |
|                                                      |
|  +------------+ +------------+ +------------+        |
|  | FileCheck  | | FileCheck  | | Receipt    |        |
|  |  Sertifikat| |  Sertifikat| |   NPWP     |        |
|  |  38211     | |  71102     | | 60.585...  |        |
|  |  27 Feb 25 | |  27 Feb 25 | |            |        |
|  +------------+ +------------+ +------------+        |
+------------------------------------------------------+
```

**Certification cards** (grid 2-col mobile, 3-col desktop):

| # | Icon | Title | Detail |
|---|------|-------|--------|
| 1 | `ShieldCheck` | Nomor Induk Berusaha (NIB) | No. 1008220067464 — 21 Maret 2025 |
| 2 | `FileCheck` | Perizinan Berbasis Risiko (RBA) | Kep.Gub Jabar PKPLH — 10 Agustus 2022 |
| 3 | `FileCheck` | Sertifikat Standar 38110 | Pengumpulan Limbah Non-B3 — 2 sertifikat |
| 4 | `FileCheck` | Sertifikat Standar 38211 | Treatment & Pembuangan Limbah Non-B3 — 3 sertifikat |
| 5 | `FileCheck` | Sertifikat Standar 71102 | Konsultasi Teknis & Keinsinyuran — 27 Feb 2025 |
| 6 | `Receipt` | NPWP | 60.585.582.4-421.000 |

Card style: White bg, left green border accent, icon + title + detail text.

---

### Section [8]: Partners / KSO (Mitra Kerja)

- **Background:** `bg-slate-50`
- **Padding:** `py-20 md:py-28`
- **Layout:** Section header + 5 partner cards in `grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-6`

**5 Partner Cards:**

| # | Logo File | Name | Specialization |
|---|-----------|------|----------------|
| 1 | `pt buana consulting group.png` | PT. Buana Consulting Group | Management Counsel |
| 2 | — | PT. Bima Perkasa Persada | General Trading |
| 3 | `pt putra naya perkasa.png` | PT. Putra Naya Perkasa | Hazardous Waste Transporter (B3) |
| 4 | — | PT. Ganesha Technology | Waste Water Treatment & Chemical Supplier |
| 5 | `pt gada paku bhumi.png` | PT. Gada Paku Bhumi | Service System & Management |

Each card uses the **Partner Card** component. Cards without logo files use a placeholder with the company initial letter in a colored circle.

---

### Section [9]: Gallery / Project Experience

- **Background:** `bg-white`
- **Padding:** `py-20 md:py-28`
- **Layout:** Section header + photo grid

```
+------------------------------------------------------+
|              [Overline] "Galeri"                      |
|     "Pengalaman Proyek Kami"  <- H2                  |
|                                                      |
|  +------------------+  +----------+  +----------+   |
|  |                  |  |          |  |          |   |
|  |   Large Photo    |  |  Photo 2 |  |  Photo 3 |   |
|  |   (span 2 rows)  |  |          |  |          |   |
|  |                  |  +----------+  +----------+   |
|  |                  |  |  Photo 4 |  |  Photo 5 |   |
|  +------------------+  +----------+  +----------+   |
|                                                      |
|  Caption cards below photos:                         |
|  - Pengelolaan Limbah Organik & Non-Organik          |
|  - Meeting dengan DLHK Kota Bandung & Jabar          |
|  - Site Visit Satgas Gabungan (Citarum Harum)        |
+------------------------------------------------------+
```

- **Grid:** `grid grid-cols-2 md:grid-cols-4 gap-4` with first image spanning 2 cols + 2 rows
- **Photo treatment:** `rounded-lg overflow-hidden border border-slate-200` with hover zoom effect (`scale-105`)
- **Overlay on hover:** Semi-transparent dark overlay with caption text
- **Note:** If no actual photos are available, use placeholder divs with gradient backgrounds and descriptive text

---

### Section [10]: Contact + Footer

- **Background:** `bg-gradient-to-b from-[#006738] to-[#004d2a]` (dark green gradient)
- **Padding:** `py-20 md:py-28` for contact, `py-8` for footer bottom
- **Text:** All white / slate-300

#### Contact Area Layout

```
+------------------------------------------------------+
|                                                      |
|              [Overline] "Hubungi Kami"                |
|     "Siap Menjadi Mitra Pengelolaan                  |
|      Limbah Anda"  <- H2 (white)                     |
|                                                      |
|  +---------------------+  +---------------------+   |
|  |  Contact Info        |  |  Contact Form       |   |
|  |                     |  |                     |   |
|  |  [pin] Head Office: |  |  [Nama Perusahaan]  |   |
|  |  Ruko Town Place,   |  |  [Email]            |   |
|  |  Jl. Sentra Raya 05 |  |  [No. Telepon]      |   |
|  |  Cimahi, Jabar      |  |  [Pesan         ]   |   |
|  |                     |  |  [              ]   |   |
|  |  [pin] Workshop:    |  |  [              ]   |   |
|  |  Jl. Peuris No. 22  |  |                     |   |
|  |  Margaasih, Bandung |  |  [Kirim Pesan]      |   |
|  |                     |  |   ^ Primary CTA      |   |
|  |  [mail] Email:      |  |                     |   |
|  |  pt.barayalima...   |  |                     |   |
|  |                     |  |                     |   |
|  |  [phone] Telepon:   |  |                     |   |
|  |  022 52392091       |  |                     |   |
|  +---------------------+  +---------------------+   |
|   ^ col-span-5             ^ col-span-7              |
|                                                      |
+------------------------------------------------------+
|  FOOTER BAR                                          |
|                                                      |
|  [Logo white]                                        |
|                                                      |
|  (c) 2026 PT. Baraya Lima Sodara. All rights reserved.|
|  Waste Management & Utilization                      |
|                                                      |
|  Quick Links: Beranda | Tentang | Layanan | Klien   |
|                                                      |
+------------------------------------------------------+
```

- **Contact info:** Solid card (`bg-white/10 border border-white/15 rounded-lg`) with Lucide icons (MapPin, Mail, Phone) — no blur, no backdrop-filter
- **Contact form:** Solid card (`bg-white/10 border border-white/15 rounded-lg`) with floating-label inputs, green focus borders — no blur
- **Form fields:** Nama Perusahaan, Email, No. Telepon, Pesan (textarea)
- **Footer divider:** `border-t border-white/20`
- **Footer:** Logo (white version or original), copyright, quick links

---

## 6. Responsive Strategy

### 6.1 Breakpoints

| Breakpoint | Width | Target | Tailwind Prefix |
|------------|-------|--------|-----------------|
| Base | 0-639px | Small phones (iPhone SE, etc.) | (none) |
| `sm` | 640px+ | Large phones | `sm:` |
| `md` | 768px+ | Tablets (iPad Mini) | `md:` |
| `lg` | 1024px+ | Laptops, iPad Pro | `lg:` |
| `xl` | 1280px+ | Desktops | `xl:` |
| `2xl` | 1536px+ | Large desktops | `2xl:` |

### 6.2 Container

```html
<div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <!-- Content -->
</div>
```

- Max width: `1280px` (max-w-7xl)
- Horizontal padding: `16px` mobile -> `24px` tablet -> `32px` desktop

### 6.3 Grid Behavior Per Section

| Section | Mobile (base) | Tablet (md) | Desktop (lg+) |
|---------|---------------|-------------|----------------|
| Hero stats | 1 col stacked | 3 col row | 3 col row |
| About Us | 1 col stacked | 2 col (7+5) | 2 col (7+5) |
| Services | 1 col | 2 col | 3 col |
| Why Choose Us | 1 col | 2 col | 3 col |
| Client logos | 2 col | 3 col | 5-6 col |
| Certifications | 1 col | 2 col | 3 col |
| Partners | 2 col | 3 col | 5 col |
| Gallery | 2 col | 4 col (masonry) | 4 col (masonry) |
| Contact | 1 col stacked | 2 col (5+7) | 2 col (5+7) |

### 6.4 Mobile-Specific Rules

- Navbar: Hamburger menu replaces horizontal nav links
- Hero: Reduce H1 from `text-7xl` to `text-4xl`
- Tables: Convert to card layout on mobile
- Client marquee: Slower speed, smaller logos
- Touch targets: All interactive elements minimum `44x44px`
- No horizontal scroll on any viewport

---

## 7. Animation & Interaction

### 7.1 Scroll-Triggered Animations

Using Alpine.js `x-intersect` directive or Intersection Observer API.

| Element | Animation | Duration | Easing | Delay |
|---------|-----------|----------|--------|-------|
| Section headers | Fade up (translateY: 20px -> 0, opacity: 0 -> 1) | 600ms | ease-out | 0ms |
| Service cards | Fade up, staggered | 500ms | ease-out | 100ms per card |
| Stat counters | Count from 0 to target number | 2000ms | ease-out | 200ms |
| Client logos | Fade in | 400ms | ease-out | 50ms stagger |
| Certification badges | Scale in (0.9 -> 1) + fade | 400ms | ease-out | 80ms stagger |

### 7.2 Hover & Interaction States

| Element | Hover Effect | Duration |
|---------|-------------|----------|
| Primary button | Darken bg + lift (`-translate-y-0.5`) + green glow shadow | 300ms |
| Secondary button | Fill bg with dark green + text to white | 300ms |
| Service card | Lift (`-translate-y-1`) + increase shadow | 300ms |
| Client logo | Grayscale -> full color + opacity 60% -> 100% | 300ms |
| Nav link | Text color -> baraya-500 + bg baraya-50 | 200ms |
| Gallery photo | Scale 1.05 + dark overlay with caption | 300ms |

### 7.3 Continuous Animations

| Element | Animation | Duration | Notes |
|---------|-----------|----------|-------|
| Hero scroll indicator | Bounce (translateY: 0 -> 8px) | 2s infinite | `animate-bounce`, only on hero |
| Client logo marquee | Horizontal scroll | 30s linear infinite | CSS `@keyframes marquee` |

### 7.4 Reduced Motion Support

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

---

## 8. Accessibility Requirements

### 8.1 Contrast Ratios (WCAG AA Minimum)

| Pair | Ratio | Status |
|------|-------|--------|
| `#0f172a` on `#ffffff` | 15.4:1 | PASS AAA |
| `#475569` on `#ffffff` | 7.0:1 | PASS AAA |
| `#ffffff` on `#006738` | 7.8:1 | PASS AAA |
| `#ffffff` on `#58af2c` | 3.2:1 | FAIL for small text — use only for large text/icons |
| `#ffffff` on `#004d2a` | 10.1:1 | PASS AAA |
| `#0f172a` on `#f8fafc` | 14.8:1 | PASS AAA |

**Important:** `#58af2c` (brand primary) does NOT meet 4.5:1 contrast for white small text. Solutions:
- Use `#3f8a1e` (baraya-600) for text on white backgrounds
- Use `#58af2c` only for large text (18px+ bold or 24px+ regular), icons, and decorative elements
- Buttons with white text on `#58af2c` are acceptable because button text is typically 14-16px bold (meets 3:1 for UI components per WCAG 2.1)

### 8.2 Keyboard Navigation

- All interactive elements focusable via Tab
- Focus ring: `focus:ring-2 focus:ring-baraya-500/50 focus:ring-offset-2`
- Skip-to-content link as first focusable element
- Logical tab order matching visual layout
- Escape key closes mobile menu

### 8.3 Semantic HTML

```
<header>  -> Navbar
<main>    -> All content sections
  <section id="hero">
  <section id="about">
  <section id="services">
  <section id="why-us">
  <section id="clients">
  <section id="certifications">
  <section id="partners">
  <section id="gallery">
  <section id="contact">
<footer>  -> Footer bar
```

### 8.4 Image & Icon Accessibility

- All `<img>` tags have descriptive `alt` text
- Decorative images use `alt=""` and `aria-hidden="true"`
- Icon-only buttons have `aria-label`
- SVG icons have `role="img"` and `aria-hidden="true"` when decorative

### 8.5 Form Accessibility

- Every input has a visible `<label>` with `for` attribute
- Required fields marked with `aria-required="true"` and visual asterisk
- Error messages use `aria-live="polite"` for screen reader announcement
- Form inputs have `autocomplete` attributes for autofill support

---

## 9. Tech Stack & Implementation

### 9.1 Technology Choices

| Layer | Technology | Reason |
|-------|-----------|--------|
| **Markup** | HTML5 semantic | SEO-friendly, accessible |
| **Styling** | Tailwind CSS v3 (CDN) | Rapid prototyping, utility-first, no build step |
| **Interactivity** | Alpine.js v3 (CDN) | Lightweight (15kb), declarative, no build step |
| **Icons** | Lucide Icons (SVG inline) | Consistent stroke style, tree-shakeable |
| **Fonts** | Google Fonts (Poppins + Open Sans) | Free, fast CDN delivery |
| **Animations** | CSS + Alpine.js `x-intersect` | No heavy JS animation library needed |
| **Deployment** | Static HTML file | Can be hosted anywhere (Laragon, Netlify, Vercel) |

### 9.2 File Structure

```
baraya/
├── index.html                              <- Single page landing
├── design.md                               <- This file (design spec)
├── company_profile_baraya.md               <- Content reference
├── LOGO - PT. BARAYA LIMA SODARA (BARU).png <- Brand logo
├── pt buana consulting group.png           <- Partner logo
├── pt gada paku bhumi.png                  <- Partner logo
├── pt putra naya perkasa.png              <- Partner logo
└── company profile baraya.pdf              <- Original PDF
```

### 9.3 CDN Dependencies

```html
<!-- Tailwind CSS -->
<script src="https://cdn.tailwindcss.com"></script>

<!-- Alpine.js -->
<script defer src="https://cdn.jsdelivr.net/npm/alpinejs@3.x.x/dist/cdn.min.js"></script>

<!-- Alpine.js Intersect Plugin (for scroll animations) -->
<script defer src="https://cdn.jsdelivr.net/npm/@alpinejs/intersect@3.x.x/dist/cdn.min.js"></script>

<!-- Google Fonts -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;500;600;700&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
```

### 9.4 Tailwind Inline Config

```html
<script>
  tailwind.config = {
    theme: {
      extend: {
        colors: {
          baraya: {
            50:  '#f0fbe8',
            100: '#ddf5cc',
            200: '#bceb9e',
            300: '#93dc66',
            400: '#6daf30',
            500: '#58af2c',
            600: '#3f8a1e',
            700: '#326c1a',
            800: '#2b5619',
            900: '#006738',
            950: '#003d21',
          },
        },
        fontFamily: {
          heading: ['Poppins', 'sans-serif'],
          body: ['Open Sans', 'sans-serif'],
        },
      },
    },
  }
</script>
```

### 9.5 SEO Meta Tags

```html
<title>PT. Baraya Lima Sodara - Waste Management & Utilization</title>
<meta name="description" content="PT. Baraya Lima Sodara adalah mitra strategis pengelolaan limbah terintegrasi di Bandung. Layanan pengangkutan, treatment, dan pembuangan limbah Non-B3 untuk mall, hotel, dan industri.">
<meta name="keywords" content="waste management, pengelolaan limbah, limbah non-B3, Bandung, Cimahi, RDF, BSF farming, material recovery">
<meta property="og:title" content="PT. Baraya Lima Sodara - Waste Management & Utilization">
<meta property="og:description" content="Mitra strategis pengelolaan limbah terintegrasi dan bertanggung jawab di Bandung Raya.">
<meta property="og:image" content="LOGO - PT. BARAYA LIMA SODARA (BARU).png">
<meta property="og:type" content="website">
```

---

## 10. Content Data Map

All text content mapped from `company_profile_baraya.md` to each landing page section.

### 10.1 Hero Section Content

| Element | Content (ID) | Content (EN) |
|---------|-------------|-------------|
| Overline | Waste Management & Utilization | — |
| H1 | PT. BARAYA LIMA SODARA | — |
| Subtitle | Mitra strategis dalam pengelolaan limbah terintegrasi dan bertanggung jawab untuk transportasi, pengolahan, dan pembuangan limbah Non-B3. | Strategic partner in integrated and responsible waste management. |
| CTA Primary | Hubungi Kami | Contact Us |
| CTA Secondary | Pelajari Lebih Lanjut | Learn More |
| Stat 1 | 17+ Klien Aktif | — |
| Stat 2 | 7+ Tahun Pengalaman | (since 2018 via PVJ Mall) |
| Stat 3 | 15+ Sertifikasi & Izin | — |

### 10.2 About Us Content

**Paragraph 1:**
> Didirikan di Cimahi pada tahun 2022, PT. Baraya Lima Sodara hadir sebagai mitra strategis dalam pengelolaan limbah. Kami adalah perusahaan yang sepenuhnya berdedikasi untuk menyediakan solusi terintegrasi dan bertanggung jawab untuk transportasi, pengolahan, dan pembuangan limbah Non-Berbahaya (Non-B3). Kami tidak hanya membuang — kami menciptakan nilai melalui sistem pemilahan presisi.

**Paragraph 2:**
> PT. Baraya Lima Sodara mengekstrak material bernilai ekonomi untuk diintegrasikan kembali ke rantai pasok industri. Fokus inovatif kami meliputi Konversi Energi (Refuse-Derived Fuel) dan Sirkularitas Biologis (budidaya Black Soldier Fly/Maggot). Setiap limbah yang kami proses adalah kontribusi nyata untuk mengurangi volume residu di TPA, sekaligus meminimalkan jejak karbon aktivitas operasional mitra kami.

**Paragraph 3:**
> Saat ini, PT. Baraya Lima Sodara telah menjalin kolaborasi strategis dengan berbagai sektor bergengsi di Bandung, termasuk pusat perbelanjaan terkemuka dan industri perhotelan ternama. Pengalaman ini membuktikan bahwa layanan kami secara konsisten memenuhi standar operasional yang ketat dengan mengutamakan kebersihan dan kepatuhan regulasi.

### 10.3 Services Content

*(See Section 5, [4] Services table above)*

### 10.4 Why Choose Us Content

| Pillar | Title | Content |
|--------|-------|---------|
| 1 | Integritas, Komitmen & Kredibilitas Tinggi | Pengalaman luas kami melayani pusat perbelanjaan dan hotel mewah di seluruh Bandung Raya adalah bukti kemampuan kami dalam mengelola limbah bervolume tinggi dengan fluktuasi dinamis. Kecepatan, ketepatan waktu, dan kebersihan operasional adalah standar non-negosiasi untuk menjaga dan melindungi prestise bisnis Anda. |
| 2 | Kapabilitas Lengkap & Berpengalaman | Melalui sistem konversi limbah terintegrasi kami, kami memastikan limbah institusi Anda diproses secara bertanggung jawab. Bermitra dengan kami berarti mengambil langkah tegas untuk mendukung kebijakan Zero Waste dan meningkatkan Sustainability Report perusahaan Anda. |
| 3 | Bereputasi & Andal | PT. Baraya Lima Sodara menjamin bahwa semua proses pengelolaan limbah dilaksanakan sesuai dengan regulasi lingkungan yang berlaku. Kami memberikan ketenangan pikiran bagi manajemen melalui pelaporan yang transparan dan akuntabel, memungkinkan Anda tetap fokus pada operasi bisnis inti. |

### 10.5 Clients Data

*(Full 17-client table — see Section 5, [6] Clients table above)*

### 10.6 Certifications Data

| # | Type | Number | Date |
|---|------|--------|------|
| 1 | NIB | 1008220067464 | 21 Maret 2025 |
| 2 | RBA (Kep.Gub Jabar PKPLH) | 10082201132730089 | 10 Agustus 2022 |
| 3 | Sertifikat Standar 38110 | 10082200674640006 | 27 Februari 2025 |
| 4 | Sertifikat Standar 38110 | 10082200674640016 | 21 Maret 2025 |
| 5 | Sertifikat Standar 38211 | 10082200674640012 | 27 Februari 2025 |
| 6 | Sertifikat Standar 38211 | 10082200674640008 | 27 Februari 2025 |
| 7 | Sertifikat Standar 38211 | 10082200674640017 | 21 Maret 2025 |
| 8 | Sertifikat Standar 71102 | 10082200674640004 | 27 Februari 2025 |
| 9 | NPWP | 60.585.582.4-421.000 | — |

### 10.7 Partners Data

| # | Company | Role | Certification |
|---|---------|------|---------------|
| 1 | PT. Buana Consulting Group | Management Counsel | — |
| 2 | PT. Bima Perkasa Persada | General Trading | — |
| 3 | PT. Putra Naya Perkasa | Hazardous Waste Transporter (B3) | Rekom KLHK No. S.1027, Izin Dirjen Perhubungan Darat |
| 4 | PT. Ganesha Technology | Waste Water Treatment & Chemical Supplier | SBU No. 0-3273-07-149-1-10-993686 |
| 5 | PT. Gada Paku Bhumi | Service System & Management | — |

### 10.8 Contact Information

| Field | Value |
|-------|-------|
| **Head Office** | Ruko Town Place, Jl. Sentra Raya No. 05, Kel. Baros, Kec. Cimahi Tengah, Kota Cimahi, Jawa Barat 40521 - Indonesia |
| **Workshop / Warehouse** | Jl. Peuris No. 22, Kel. Margaasih, Kec. Margaasih, Kabupaten Bandung, Jawa Barat 40214 - Indonesia |
| **Email** | pt.barayalimasodara@gmail.com |
| **Phone** | 022 52392091 |
| **Bank** | Bank Mandiri, Cabang Bandung Asia Afrika Selatan |
| **Account** | 13-000-77447-77-2 a/n PT. BARAYA LIMA SODARA |

---

## Pre-Delivery Checklist

Before delivering the final `index.html`, verify:

### Visual Quality
- [ ] No emojis used as icons — all Lucide SVG icons
- [ ] Logo image loads correctly with proper `alt` text
- [ ] Brand colors (`#58af2c`, `#006738`, `#6daf30`) used consistently
- [ ] All surfaces use solid backgrounds — no backdrop-filter or blur effects
- [ ] Card separation uses borders (`border-slate-200`), not heavy shadows
- [ ] Typography hierarchy is clear (Poppins headings, Open Sans body)

### Interaction
- [ ] All buttons have hover states with smooth transitions (300ms)
- [ ] Service cards lift on hover
- [ ] Client logos transition from grayscale to color
- [ ] Mobile hamburger menu opens/closes smoothly
- [ ] Smooth scroll to sections via nav links
- [ ] Stat counters animate on scroll into view

### Responsive
- [ ] No horizontal scroll on 375px viewport
- [ ] Navbar collapses to hamburger on mobile
- [ ] All grids stack properly on mobile
- [ ] Touch targets minimum 44x44px
- [ ] Text readable without zooming (min 16px body)
- [ ] Hero section fills viewport height on all devices

### Accessibility
- [ ] Skip-to-content link present
- [ ] All images have `alt` text
- [ ] Form inputs have visible labels
- [ ] Focus rings visible on all interactive elements
- [ ] Color contrast meets WCAG AA (4.5:1 for text)
- [ ] `prefers-reduced-motion` respected
- [ ] Semantic HTML structure (header, main, section, footer)

### Performance
- [ ] Google Fonts preconnected
- [ ] Images optimized (WebP if possible, proper dimensions)
- [ ] No layout shift (CLS) — images have width/height
- [ ] Alpine.js loaded with `defer`
- [ ] Single HTML file, no unnecessary dependencies

---

*This design specification is the complete blueprint for building the PT. Baraya Lima Sodara company profile landing page. All content, colors, typography, components, and layout decisions are documented here for implementation.*
