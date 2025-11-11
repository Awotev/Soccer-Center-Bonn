# 🎨 Soccer Center Bonn - Design-Alternativen

## 📊 Aktuelles Design - Analyse

**Probleme identifiziert:**
- ❌ Icons zu verspielt (📅 ⚽ 🏖️ ❓ ℹ️)
- ❌ Emoji-basierte Navigation wirkt unprofessionell
- ❌ Kinder-Geburtstagspaket-Icon (🎈) zu casual
- ❌ Inkonsistente visuelle Sprache

**Stärken:**
- ✅ Klare Farbcodierung (Grün = verfügbar, Rot = gebucht)
- ✅ Gute Tabellenstruktur
- ✅ Übersichtliche Grid-Darstellung
- ✅ Funktionale Filter-Buttons

---

## 🎯 Design-Alternative 1: SPORTLICH & DYNAMISCH

### Konzept
**Inspiration:** Moderne Sport-Apps (Adidas, Nike Training, Strava)
**Zielgruppe:** Aktive Sportler, Teams, Vereine
**Gefühl:** Energie, Bewegung, Performance

### Farbschema
```css
/* Primary Colors - Energetisch */
--primary-green: #00D084;      /* Neon Green (verfügbar) */
--primary-red: #FF1744;        /* Sport Red (gebucht) */
--primary-dark: #0A1929;       /* Deep Navy (Background) */
--primary-white: #FFFFFF;      /* Clean White */

/* Accent Colors */
--accent-yellow: #FFD700;      /* Gold (Highlights) */
--accent-cyan: #00E5FF;        /* Cyan (Hover States) */

/* Gradients */
--gradient-primary: linear-gradient(135deg, #00D084 0%, #00C853 100%);
--gradient-dark: linear-gradient(180deg, #0A1929 0%, #1A2332 100%);
```

### Typography
```css
/* Font Stack */
--font-primary: 'Inter', 'SF Pro Display', -apple-system, sans-serif;
--font-accent: 'Rajdhani', 'Roboto Condensed', sans-serif; /* Sport-Look */

/* Sizes - Kräftig & Lesbar */
--text-hero: 3rem;           /* 48px - Bold */
--text-h1: 2rem;             /* 32px - Bold */
--text-h2: 1.5rem;           /* 24px - Semibold */
--text-body: 1rem;           /* 16px - Regular */
--text-small: 0.875rem;      /* 14px - Medium */

/* Weights */
--weight-bold: 700;
--weight-semibold: 600;
--weight-medium: 500;
```

### UI-Elemente

#### Header/Navigation
```css
.header {
  background: linear-gradient(180deg, #0A1929 0%, #1A2332 100%);
  border-bottom: 3px solid #00D084;
  box-shadow: 0 4px 20px rgba(0, 208, 132, 0.15);
}

.logo {
  /* Minimalistisches Soccer Center Logo */
  /* Kein Emoji, sondern SVG mit Fußball-Hexagon */
  font-weight: 700;
  letter-spacing: -0.5px;
}

.nav-item {
  background: transparent;
  color: #FFFFFF;
  border-bottom: 3px solid transparent;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.nav-item.active {
  border-bottom-color: #00D084;
  color: #00D084;
}

.nav-item:hover {
  border-bottom-color: #00E5FF;
  transform: translateY(-2px);
}
```

#### Date Navigation
```css
.date-navigator {
  background: #FFFFFF;
  border-radius: 12px;
  padding: 1.5rem;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
  display: flex;
  gap: 1rem;
  align-items: center;
}

.date-button {
  /* Kein Emoji - SVG Arrow Icons */
  background: linear-gradient(135deg, #00D084 0%, #00C853 100%);
  color: white;
  border: none;
  border-radius: 8px;
  padding: 0.75rem 1rem;
  font-weight: 600;
  box-shadow: 0 4px 12px rgba(0, 208, 132, 0.25);
  transition: all 0.2s;
}

.date-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 16px rgba(0, 208, 132, 0.35);
}

.date-button:disabled {
  background: #E0E0E0;
  cursor: not-allowed;
  box-shadow: none;
}

.date-display {
  /* Großes, lesbares Datum */
  font-family: 'Rajdhani', sans-serif;
  font-size: 1.5rem;
  font-weight: 700;
  color: #0A1929;
  padding: 0.75rem 1.5rem;
  background: #F5F5F5;
  border-radius: 8px;
  border: 2px solid #00D084;
}
```

#### Court Filter Buttons
```css
.filter-group {
  display: flex;
  gap: 0.75rem;
  background: #F5F5F5;
  padding: 0.5rem;
  border-radius: 10px;
}

.filter-button {
  background: white;
  border: 2px solid transparent;
  border-radius: 8px;
  padding: 0.75rem 1.5rem;
  font-weight: 600;
  color: #0A1929;
  transition: all 0.2s;
  position: relative;
  overflow: hidden;
}

/* Icon als SVG statt Emoji */
.filter-button::before {
  content: '';
  /* SVG Background Icon */
  width: 20px;
  height: 20px;
  margin-right: 8px;
}

.filter-button.active {
  background: linear-gradient(135deg, #00D084 0%, #00C853 100%);
  color: white;
  border-color: #00D084;
  box-shadow: 0 4px 12px rgba(0, 208, 132, 0.3);
}

.filter-button:hover:not(.active) {
  border-color: #00D084;
  transform: translateY(-2px);
}
```

#### Time Grid (Haupttabelle)
```css
.time-grid {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.time-grid-header {
  background: linear-gradient(180deg, #0A1929 0%, #1A2332 100%);
  color: white;
  font-family: 'Rajdhani', sans-serif;
  font-weight: 700;
  font-size: 1.125rem;
  padding: 1rem;
  text-align: center;
  border-bottom: 3px solid #00D084;
}

.time-slot {
  font-family: 'Inter', sans-serif;
  font-weight: 600;
  color: #0A1929;
  background: #F5F5F5;
  padding: 0.75rem;
  border-right: 1px solid #E0E0E0;
}

.slot-available {
  background: linear-gradient(135deg, #00D084 0%, #00C853 100%);
  color: white;
  font-weight: 700;
  border: none;
  cursor: pointer;
  position: relative;
  overflow: hidden;
  transition: all 0.2s;
}

.slot-available::after {
  /* Subtiler Shine-Effekt */
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: linear-gradient(
    45deg,
    transparent,
    rgba(255, 255, 255, 0.1),
    transparent
  );
  transform: rotate(45deg);
  animation: shine 3s infinite;
}

@keyframes shine {
  0% { transform: translateX(-100%) rotate(45deg); }
  100% { transform: translateX(100%) rotate(45deg); }
}

.slot-available:hover {
  transform: scale(1.05);
  box-shadow: 0 4px 16px rgba(0, 208, 132, 0.4);
}

.slot-booked {
  background: #FF1744;
  color: white;
  font-weight: 600;
  cursor: not-allowed;
  opacity: 0.9;
}

.slot-price {
  font-size: 1.125rem;
  font-weight: 700;
}
```

#### Booking Form
```css
.booking-form {
  background: white;
  border-radius: 12px;
  padding: 2rem;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.12);
  border-top: 4px solid #00D084;
}

.form-input {
  background: #F5F5F5;
  border: 2px solid transparent;
  border-radius: 8px;
  padding: 0.875rem 1rem;
  font-size: 1rem;
  transition: all 0.2s;
}

.form-input:focus {
  background: white;
  border-color: #00D084;
  box-shadow: 0 0 0 3px rgba(0, 208, 132, 0.1);
  outline: none;
}

.submit-button {
  background: linear-gradient(135deg, #00D084 0%, #00C853 100%);
  color: white;
  border: none;
  border-radius: 8px;
  padding: 1rem 2rem;
  font-size: 1.125rem;
  font-weight: 700;
  box-shadow: 0 4px 16px rgba(0, 208, 132, 0.3);
  transition: all 0.2s;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.submit-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(0, 208, 132, 0.4);
}
```

### Icons (SVG statt Emoji)
```html
<!-- Arrow Left -->
<svg class="icon-arrow-left" viewBox="0 0 24 24">
  <path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"/>
</svg>

<!-- Arrow Right -->
<svg class="icon-arrow-right" viewBox="0 0 24 24">
  <path d="M10 6L8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z"/>
</svg>

<!-- Soccer Ball (minimalistisch) -->
<svg class="icon-soccer" viewBox="0 0 24 24">
  <circle cx="12" cy="12" r="10" stroke="currentColor" fill="none" stroke-width="2"/>
  <path d="M12 2 L14 8 L20 8 L15 12 L17 18 L12 14 L7 18 L9 12 L4 8 L10 8 Z"/>
</svg>

<!-- Beach (Wellen) -->
<svg class="icon-beach" viewBox="0 0 24 24">
  <path d="M2 16c2-2 4-2 6 0s4 2 6 0 4-2 6 0 4 2 6 0"/>
  <path d="M2 12c2-2 4-2 6 0s4 2 6 0 4-2 6 0 4 2 6 0"/>
</svg>

<!-- Calendar -->
<svg class="icon-calendar" viewBox="0 0 24 24">
  <rect x="3" y="4" width="18" height="18" rx="2" stroke="currentColor" fill="none"/>
  <line x1="16" y1="2" x2="16" y2="6" stroke="currentColor"/>
  <line x1="8" y1="2" x2="8" y2="6" stroke="currentColor"/>
  <line x1="3" y1="10" x2="21" y2="10" stroke="currentColor"/>
</svg>
```

### Mockup-Beschreibung

```
┌─────────────────────────────────────────────────────────────────┐
│ [HEXAGON LOGO] SOCCER CENTER BONN                               │
│                                                                 │
│ [Planer] [Nutzerkonto] [Buchungsübersicht]          test@test  │
│─────────────────────────────────────────────────────────────────│
│                                                                 │
│  [<]  2025-10-09  [>]  [HEUTE]                                 │
│                                                                 │
│  [Alle Plätze]  [⚽ Fußball]  [🌊 Beach]                        │
│                                                                 │
│  Platzbelegung: Donnerstag 9. Oktober 2025 (KW 41)            │
│                                                                 │
│  ┌──────┬─────────┬─────────┬─────────┬────────┬────────┬─────┐
│  │ Zeit │ Soccer1 │ Soccer2 │ Soccer3 │ Beach1 │ Beach2 │Beach3│
│  ├──────┼─────────┼─────────┼─────────┼────────┼────────┼─────┤
│  │21:00 │  34 €   │  34 €   │  34 €   │GEBUCHT │  10 €  │10 € │
│  │      │ [GRÜN]  │ [GRÜN]  │ [GRÜN]  │  [ROT] │ [GRÜN] │[GRÜN]│
│  ├──────┼─────────┼─────────┼─────────┼────────┼────────┼─────┤
│  │21:30 │  34 €   │  34 €   │GEBUCHT  │  10 €  │  10 €  │10 € │
│  └──────┴─────────┴─────────┴─────────┴────────┴────────┴─────┘
│                                                                 │
│  ┌─────────────── RESERVIERUNG ──────────────────────────────┐ │
│  │ Platz: [Soccer1 ▼]    Von: [23:00 ▼]   Dauer: [1.0h ▼]   │ │
│  │                                                            │ │
│  │ für: test@test                                             │ │
│  │                                                            │ │
│  │ [Zeiten und Preise >]  [Kinder-Geburtstag >]              │ │
│  │                                                            │ │
│  │                              [JETZT RESERVIEREN]           │ │
│  └────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

**Besonderheiten:**
- Dunkler Header mit Neon-Akzenten
- Große, klare Buttons mit Gradients
- Kräftige Typografie (Rajdhani für Headlines)
- Minimale, professionelle SVG-Icons
- Energetische Grün-/Rot-Kontraste
- Subtile Animationen (Hover, Shine-Effekt)

---

## 🚀 Design-Alternative 2: FUTURISTISCH & TECH

### Konzept
**Inspiration:** Cyberpunk, Tesla UI, Gaming Interfaces (Valorant, Apex)
**Zielgruppe:** Tech-affine Nutzer, junge Erwachsene, Modern
**Gefühl:** Innovation, Präzision, Digital

### Farbschema
```css
/* Primary Colors - Cyber */
--cyber-blue: #00F0FF;         /* Neon Cyan */
--cyber-purple: #A855F7;       /* Electric Purple */
--cyber-pink: #FF006E;         /* Hot Pink */
--cyber-dark: #0D0D0D;         /* Almost Black */
--cyber-darker: #050505;       /* True Black */

/* Accent Colors */
--accent-green: #39FF14;       /* Neon Green (verfügbar) */
--accent-red: #FF073A;         /* Cyber Red (gebucht) */
--accent-yellow: #FFEA00;      /* Electric Yellow */

/* Gradients */
--gradient-cyber: linear-gradient(135deg, #00F0FF 0%, #A855F7 100%);
--gradient-dark: linear-gradient(180deg, #0D0D0D 0%, #1A1A1A 100%);
--gradient-glow: radial-gradient(circle, rgba(0,240,255,0.2) 0%, transparent 70%);
```

### Typography
```css
/* Font Stack - Futuristisch */
--font-primary: 'Orbitron', 'Exo 2', 'Rajdhani', sans-serif;
--font-mono: 'Fira Code', 'JetBrains Mono', monospace;

/* Sizes - Technisch */
--text-hero: 3.5rem;         /* 56px - Black */
--text-h1: 2.5rem;           /* 40px - Bold */
--text-h2: 1.75rem;          /* 28px - Bold */
--text-body: 1rem;           /* 16px - Medium */
--text-small: 0.875rem;      /* 14px - Regular */
--text-code: 0.875rem;       /* 14px - Mono */

/* Weights */
--weight-black: 900;
--weight-bold: 700;
--weight-medium: 500;
```

### UI-Elemente

#### Header/Navigation
```css
.header {
  background: #0D0D0D;
  border-bottom: 2px solid #00F0FF;
  box-shadow:
    0 0 20px rgba(0, 240, 255, 0.3),
    0 4px 30px rgba(0, 0, 0, 0.8);
  position: relative;
}

.header::after {
  /* Scanline-Effekt */
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 2px,
    rgba(0, 240, 255, 0.03) 2px,
    rgba(0, 240, 255, 0.03) 4px
  );
  pointer-events: none;
}

.logo {
  font-family: 'Orbitron', sans-serif;
  font-weight: 900;
  text-transform: uppercase;
  letter-spacing: 2px;
  color: #00F0FF;
  text-shadow:
    0 0 10px rgba(0, 240, 255, 0.8),
    0 0 20px rgba(0, 240, 255, 0.5),
    0 0 30px rgba(0, 240, 255, 0.3);
}

.nav-item {
  background: transparent;
  color: #FFFFFF;
  border: 2px solid transparent;
  border-radius: 4px;
  padding: 0.75rem 1.5rem;
  font-family: 'Orbitron', sans-serif;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 1px;
  position: relative;
  overflow: hidden;
  transition: all 0.3s;
}

.nav-item::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(0, 240, 255, 0.3), transparent);
  transition: left 0.5s;
}

.nav-item:hover::before {
  left: 100%;
}

.nav-item.active {
  border-color: #00F0FF;
  color: #00F0FF;
  box-shadow:
    0 0 10px rgba(0, 240, 255, 0.5),
    inset 0 0 10px rgba(0, 240, 255, 0.2);
}
```

#### Date Navigation
```css
.date-navigator {
  background: linear-gradient(180deg, #0D0D0D 0%, #1A1A1A 100%);
  border: 2px solid #00F0FF;
  border-radius: 8px;
  padding: 1.5rem;
  box-shadow:
    0 0 20px rgba(0, 240, 255, 0.3),
    inset 0 0 30px rgba(0, 240, 255, 0.05);
  position: relative;
}

.date-navigator::before {
  /* Corner Brackets */
  content: '';
  position: absolute;
  top: -2px;
  left: -2px;
  width: 20px;
  height: 20px;
  border-top: 3px solid #A855F7;
  border-left: 3px solid #A855F7;
}

.date-navigator::after {
  content: '';
  position: absolute;
  bottom: -2px;
  right: -2px;
  width: 20px;
  height: 20px;
  border-bottom: 3px solid #A855F7;
  border-right: 3px solid #A855F7;
}

.date-button {
  background: linear-gradient(135deg, #00F0FF 0%, #A855F7 100%);
  color: #0D0D0D;
  border: none;
  border-radius: 4px;
  padding: 0.75rem 1.25rem;
  font-family: 'Orbitron', sans-serif;
  font-weight: 700;
  text-transform: uppercase;
  box-shadow:
    0 0 15px rgba(0, 240, 255, 0.5),
    0 4px 15px rgba(0, 0, 0, 0.5);
  transition: all 0.2s;
  position: relative;
}

.date-button:hover {
  box-shadow:
    0 0 25px rgba(0, 240, 255, 0.8),
    0 4px 20px rgba(0, 0, 0, 0.7);
  transform: translateY(-2px);
}

.date-button:disabled {
  background: #1A1A1A;
  color: #555;
  box-shadow: none;
  cursor: not-allowed;
}

.date-display {
  font-family: 'Fira Code', monospace;
  font-size: 1.5rem;
  font-weight: 700;
  color: #00F0FF;
  padding: 0.75rem 1.5rem;
  background: #0D0D0D;
  border: 2px solid #00F0FF;
  border-radius: 4px;
  text-shadow: 0 0 10px rgba(0, 240, 255, 0.8);
  box-shadow: inset 0 0 20px rgba(0, 240, 255, 0.1);
}
```

#### Court Filter Buttons
```css
.filter-group {
  display: flex;
  gap: 1rem;
  background: #0D0D0D;
  padding: 0.75rem;
  border: 2px solid #1A1A1A;
  border-radius: 8px;
}

.filter-button {
  background: #1A1A1A;
  border: 2px solid #333;
  border-radius: 4px;
  padding: 0.875rem 1.5rem;
  font-family: 'Orbitron', sans-serif;
  font-weight: 700;
  color: #FFFFFF;
  text-transform: uppercase;
  letter-spacing: 1px;
  position: relative;
  overflow: hidden;
  transition: all 0.3s;
  clip-path: polygon(10px 0, 100% 0, 100% calc(100% - 10px), calc(100% - 10px) 100%, 0 100%, 0 10px);
}

.filter-button::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 0;
  height: 0;
  background: radial-gradient(circle, rgba(0, 240, 255, 0.3) 0%, transparent 70%);
  transform: translate(-50%, -50%);
  transition: width 0.5s, height 0.5s;
}

.filter-button:hover::before {
  width: 300px;
  height: 300px;
}

.filter-button.active {
  background: linear-gradient(135deg, #00F0FF 0%, #A855F7 100%);
  border-color: #00F0FF;
  color: #0D0D0D;
  box-shadow:
    0 0 20px rgba(0, 240, 255, 0.6),
    inset 0 0 20px rgba(255, 255, 255, 0.2);
}
```

#### Time Grid (Haupttabelle)
```css
.time-grid {
  background: #0D0D0D;
  border: 2px solid #00F0FF;
  border-radius: 8px;
  overflow: hidden;
  box-shadow:
    0 0 30px rgba(0, 240, 255, 0.3),
    0 8px 40px rgba(0, 0, 0, 0.8);
}

.time-grid-header {
  background: linear-gradient(180deg, #1A1A1A 0%, #0D0D0D 100%);
  color: #00F0FF;
  font-family: 'Orbitron', sans-serif;
  font-weight: 900;
  font-size: 1.125rem;
  text-transform: uppercase;
  letter-spacing: 2px;
  padding: 1rem;
  text-align: center;
  border-bottom: 2px solid #00F0FF;
  text-shadow: 0 0 10px rgba(0, 240, 255, 0.8);
}

.time-slot {
  font-family: 'Fira Code', monospace;
  font-weight: 600;
  color: #00F0FF;
  background: #1A1A1A;
  padding: 0.75rem;
  border-right: 1px solid #333;
  text-shadow: 0 0 5px rgba(0, 240, 255, 0.5);
}

.slot-available {
  background: linear-gradient(135deg, #39FF14 0%, #00FF88 100%);
  color: #0D0D0D;
  font-family: 'Orbitron', sans-serif;
  font-weight: 700;
  border: none;
  cursor: pointer;
  position: relative;
  transition: all 0.3s;
  box-shadow: inset 0 0 20px rgba(255, 255, 255, 0.2);
}

.slot-available::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.4), transparent);
  transition: left 0.5s;
}

.slot-available:hover::before {
  left: 100%;
}

.slot-available:hover {
  box-shadow:
    0 0 25px rgba(57, 255, 20, 0.8),
    inset 0 0 30px rgba(255, 255, 255, 0.3);
  transform: scale(1.05);
}

.slot-booked {
  background: #FF073A;
  color: white;
  font-family: 'Orbitron', sans-serif;
  font-weight: 600;
  cursor: not-allowed;
  text-shadow: 0 0 5px rgba(0, 0, 0, 0.5);
  box-shadow: inset 0 0 20px rgba(0, 0, 0, 0.5);
}

.slot-price {
  font-size: 1.125rem;
  font-weight: 900;
  text-shadow: 0 0 10px currentColor;
}
```

#### Booking Form
```css
.booking-form {
  background: linear-gradient(180deg, #0D0D0D 0%, #1A1A1A 100%);
  border: 2px solid #00F0FF;
  border-radius: 8px;
  padding: 2rem;
  box-shadow:
    0 0 30px rgba(0, 240, 255, 0.3),
    inset 0 0 50px rgba(0, 240, 255, 0.05);
  position: relative;
}

.booking-form::before {
  /* Glitch-Line oben */
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 2px;
  background: linear-gradient(90deg, #00F0FF, #A855F7, #FF006E);
  animation: glitch-line 3s infinite;
}

@keyframes glitch-line {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}

.form-label {
  font-family: 'Orbitron', sans-serif;
  font-weight: 700;
  color: #00F0FF;
  text-transform: uppercase;
  letter-spacing: 1px;
  font-size: 0.875rem;
}

.form-input {
  background: #1A1A1A;
  border: 2px solid #333;
  border-radius: 4px;
  padding: 0.875rem 1rem;
  font-family: 'Fira Code', monospace;
  font-size: 1rem;
  color: #FFFFFF;
  transition: all 0.3s;
}

.form-input:focus {
  background: #0D0D0D;
  border-color: #00F0FF;
  box-shadow:
    0 0 15px rgba(0, 240, 255, 0.5),
    inset 0 0 10px rgba(0, 240, 255, 0.1);
  outline: none;
}

.submit-button {
  background: linear-gradient(135deg, #00F0FF 0%, #A855F7 100%);
  color: #0D0D0D;
  border: none;
  border-radius: 4px;
  padding: 1rem 2.5rem;
  font-family: 'Orbitron', sans-serif;
  font-size: 1.125rem;
  font-weight: 900;
  text-transform: uppercase;
  letter-spacing: 2px;
  box-shadow:
    0 0 25px rgba(0, 240, 255, 0.6),
    0 4px 20px rgba(0, 0, 0, 0.5);
  transition: all 0.3s;
  position: relative;
  overflow: hidden;
}

.submit-button::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 50%;
  width: 0;
  height: 0;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.5) 0%, transparent 70%);
  transform: translate(-50%, -50%);
  transition: width 0.5s, height 0.5s;
}

.submit-button:hover::before {
  width: 400px;
  height: 400px;
}

.submit-button:hover {
  box-shadow:
    0 0 40px rgba(0, 240, 255, 1),
    0 6px 30px rgba(0, 0, 0, 0.7);
  transform: translateY(-3px);
}
```

### Mockup-Beschreibung

```
┌─────────────────────────────────────────────────────────────────┐
│ ╔══════╗ SOCCER CENTER BONN [CYBER MODE]                        │
│ ║ NEON ║                                                         │
│ ╚══════╝ [PLANER] [USER] [BOOKINGS]              test@test     │
│═════════════════════════════════════════════════════════════════│
│                                                                 │
│  [<<<]  ══ 2025-10-09 ══  [>>>]  [JETZT]                       │
│                                                                 │
│  ┌─────────┐ ┌──────────┐ ┌────────┐                           │
│  │ALL PADS │ │ FUSSBALL │ │ BEACH  │                           │
│  └─────────┘ └──────────┘ └────────┘                           │
│                                                                 │
│  >> SLOT_STATUS: THU 09.10.2025 [KW_41]                        │
│                                                                 │
│  ╔══════╦═════════╦═════════╦═════════╦════════╦════════╦══════╗
│  ║ TIME ║ SOCR_01 ║ SOCR_02 ║ SOCR_03 ║ BECH_01║ BECH_02║BECH03║
│  ╠══════╬═════════╬═════════╬═════════╬════════╬════════╬══════╣
│  ║21:00 ║  34€    ║  34€    ║  34€    ║ [BUSY] ║  10€   ║ 10€  ║
│  ║      ║ [NEON]  ║ [NEON]  ║ [NEON]  ║  [RED] ║ [NEON] ║[NEON]║
│  ╠══════╬═════════╬═════════╬═════════╬════════╬════════╬══════╣
│  ║21:30 ║  34€    ║  34€    ║ [BUSY]  ║  10€   ║  10€   ║ 10€  ║
│  ╚══════╩═════════╩═════════╩═════════╩════════╩════════╩══════╝
│                                                                 │
│  ╔═══════════════ RESERVATION_MODULE ═══════════════════════╗  │
│  ║ PAD: [SOCR_01▼]   FROM: [23:00▼]   DUR: [1.0H▼]         ║  │
│  ║                                                           ║  │
│  ║ USER: test@test                                           ║  │
│  ║                                                           ║  │
│  ║ [PRICING_INFO] [PARTY_PKG]                                ║  │
│  ║                                                           ║  │
│  ║                           [>>> BOOK_NOW <<<]              ║  │
│  ╚═══════════════════════════════════════════════════════════╝  │
└─────────────────────────────────────────────────────────────────┘
```

**Besonderheiten:**
- Schwarzer Background mit Neon-Akzenten
- Cyber-Fonts (Orbitron, Fira Code)
- Glow-Effekte überall
- Eckige Brackets & Scanlines
- Monospace-Zahlen für Tech-Look
- Futuristische Animationen (Glitch, Glow)
- ASCII-Art-Elemente

---

## 🌿 Design-Alternative 3: CLEAN & PROFESSIONAL

### Konzept
**Inspiration:** Apple, Airbnb, Stripe, moderne Business-Apps
**Zielgruppe:** Alle Altersgruppen, professionell, vertrauenswürdig
**Gefühl:** Klarheit, Zuverlässigkeit, Eleganz

### Farbschema
```css
/* Primary Colors - Minimalistisch */
--primary-blue: #2563EB;       /* Professional Blue */
--primary-green: #10B981;      /* Success Green (verfügbar) */
--primary-red: #EF4444;        /* Alert Red (gebucht) */
--primary-gray: #F9FAFB;       /* Light Background */
--primary-dark: #111827;       /* Text Dark */

/* Neutral Scale */
--gray-50: #F9FAFB;
--gray-100: #F3F4F6;
--gray-200: #E5E7EB;
--gray-300: #D1D5DB;
--gray-400: #9CA3AF;
--gray-500: #6B7280;
--gray-600: #4B5563;
--gray-700: #374151;
--gray-800: #1F2937;
--gray-900: #111827;

/* Accent Colors */
--accent-blue: #3B82F6;
--accent-green: #34D399;
--accent-orange: #F59E0B;

/* Shadows */
--shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
--shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
--shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
--shadow-xl: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
```

### Typography
```css
/* Font Stack - Professionell */
--font-primary: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
--font-display: 'Inter', sans-serif;

/* Sizes - Ausgewogen */
--text-hero: 2.25rem;        /* 36px - Semibold */
--text-h1: 1.875rem;         /* 30px - Semibold */
--text-h2: 1.5rem;           /* 24px - Semibold */
--text-h3: 1.25rem;          /* 20px - Medium */
--text-body: 1rem;           /* 16px - Regular */
--text-small: 0.875rem;      /* 14px - Regular */
--text-tiny: 0.75rem;        /* 12px - Medium */

/* Weights */
--weight-regular: 400;
--weight-medium: 500;
--weight-semibold: 600;
--weight-bold: 700;

/* Line Heights */
--leading-tight: 1.25;
--leading-normal: 1.5;
--leading-relaxed: 1.75;
```

### UI-Elemente

#### Header/Navigation
```css
.header {
  background: white;
  border-bottom: 1px solid #E5E7EB;
  box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
}

.logo {
  font-weight: 600;
  color: #111827;
  font-size: 1.25rem;
  letter-spacing: -0.025em;
}

.logo-icon {
  /* Einfaches, professionelles Icon */
  width: 32px;
  height: 32px;
  background: linear-gradient(135deg, #2563EB 0%, #3B82F6 100%);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.nav-item {
  background: transparent;
  color: #6B7280;
  border: none;
  border-bottom: 2px solid transparent;
  padding: 0.75rem 1rem;
  font-weight: 500;
  font-size: 0.875rem;
  transition: all 0.2s;
}

.nav-item:hover {
  color: #2563EB;
}

.nav-item.active {
  color: #2563EB;
  border-bottom-color: #2563EB;
}

.user-badge {
  background: #F3F4F6;
  color: #374151;
  padding: 0.5rem 1rem;
  border-radius: 9999px;
  font-size: 0.875rem;
  font-weight: 500;
}
```

#### Date Navigation
```css
.date-navigator {
  background: white;
  border: 1px solid #E5E7EB;
  border-radius: 12px;
  padding: 1.25rem;
  box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
  display: flex;
  gap: 1rem;
  align-items: center;
}

.date-button {
  background: white;
  color: #6B7280;
  border: 1px solid #D1D5DB;
  border-radius: 8px;
  padding: 0.625rem 1rem;
  font-weight: 500;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.date-button:hover:not(:disabled) {
  background: #F9FAFB;
  border-color: #2563EB;
  color: #2563EB;
}

.date-button:disabled {
  background: #F9FAFB;
  color: #D1D5DB;
  cursor: not-allowed;
}

.date-button svg {
  width: 16px;
  height: 16px;
}

.date-display {
  font-size: 1rem;
  font-weight: 600;
  color: #111827;
  padding: 0.625rem 1.25rem;
  background: #F9FAFB;
  border: 1px solid #E5E7EB;
  border-radius: 8px;
  min-width: 150px;
  text-align: center;
}

.today-button {
  background: #2563EB;
  color: white;
  border: none;
  border-radius: 8px;
  padding: 0.625rem 1rem;
  font-weight: 500;
  font-size: 0.875rem;
  transition: all 0.2s;
}

.today-button:hover {
  background: #1D4ED8;
}
```

#### Court Filter Buttons
```css
.filter-group {
  display: flex;
  gap: 0.5rem;
  background: #F9FAFB;
  padding: 0.375rem;
  border-radius: 10px;
  border: 1px solid #E5E7EB;
}

.filter-button {
  background: white;
  border: 1px solid transparent;
  border-radius: 8px;
  padding: 0.625rem 1rem;
  font-weight: 500;
  font-size: 0.875rem;
  color: #6B7280;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.filter-button svg {
  width: 16px;
  height: 16px;
}

.filter-button:hover:not(.active) {
  background: #F3F4F6;
  color: #374151;
}

.filter-button.active {
  background: #2563EB;
  color: white;
  border-color: #2563EB;
  box-shadow: 0 1px 2px 0 rgba(37, 99, 235, 0.2);
}
```

#### Time Grid (Haupttabelle)
```css
.time-grid {
  background: white;
  border: 1px solid #E5E7EB;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
}

.time-grid-header {
  background: #F9FAFB;
  color: #374151;
  font-weight: 600;
  font-size: 0.875rem;
  padding: 0.875rem;
  text-align: center;
  border-bottom: 1px solid #E5E7EB;
}

.time-slot {
  font-weight: 500;
  font-size: 0.875rem;
  color: #6B7280;
  background: #F9FAFB;
  padding: 0.75rem;
  border-right: 1px solid #E5E7EB;
  text-align: center;
}

.slot-available {
  background: #10B981;
  color: white;
  font-weight: 600;
  font-size: 0.875rem;
  border: none;
  cursor: pointer;
  transition: all 0.2s;
  position: relative;
}

.slot-available:hover {
  background: #059669;
  transform: translateY(-1px);
  box-shadow: 0 4px 6px -1px rgba(16, 185, 129, 0.2);
}

.slot-booked {
  background: #FEE2E2;
  color: #991B1B;
  font-weight: 500;
  font-size: 0.875rem;
  cursor: not-allowed;
}

.slot-price {
  font-size: 1rem;
  font-weight: 600;
  display: block;
}
```

#### Booking Form
```css
.booking-form {
  background: white;
  border: 1px solid #E5E7EB;
  border-radius: 12px;
  padding: 1.5rem;
  box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
}

.form-section-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: #111827;
  margin-bottom: 1rem;
}

.form-label {
  font-weight: 500;
  font-size: 0.875rem;
  color: #374151;
  margin-bottom: 0.375rem;
  display: block;
}

.form-input,
.form-select {
  background: white;
  border: 1px solid #D1D5DB;
  border-radius: 8px;
  padding: 0.625rem 0.875rem;
  font-size: 0.875rem;
  color: #111827;
  transition: all 0.2s;
  width: 100%;
}

.form-input:focus,
.form-select:focus {
  border-color: #2563EB;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
  outline: none;
}

.info-button {
  background: #F3F4F6;
  color: #6B7280;
  border: 1px solid #E5E7EB;
  border-radius: 8px;
  padding: 0.625rem 1rem;
  font-weight: 500;
  font-size: 0.875rem;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.info-button:hover {
  background: #E5E7EB;
  color: #374151;
}

.submit-button {
  background: #2563EB;
  color: white;
  border: none;
  border-radius: 8px;
  padding: 0.875rem 1.5rem;
  font-size: 1rem;
  font-weight: 600;
  box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
  transition: all 0.2s;
  width: 100%;
}

.submit-button:hover {
  background: #1D4ED8;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
}

.submit-button:active {
  background: #1E40AF;
  transform: translateY(1px);
}
```

### Icons (SVG - Minimalistisch)
```html
<!-- Chevron Left -->
<svg viewBox="0 0 20 20" fill="currentColor">
  <path fill-rule="evenodd" d="M12.707 5.293a1 1 0 010 1.414L9.414 10l3.293 3.293a1 1 0 01-1.414 1.414l-4-4a1 1 0 010-1.414l4-4a1 1 0 011.414 0z" clip-rule="evenodd"/>
</svg>

<!-- Chevron Right -->
<svg viewBox="0 0 20 20" fill="currentColor">
  <path fill-rule="evenodd" d="M7.293 14.707a1 1 0 010-1.414L10.586 10 7.293 6.707a1 1 0 011.414-1.414l4 4a1 1 0 010 1.414l-4 4a1 1 0 01-1.414 0z" clip-rule="evenodd"/>
</svg>

<!-- Calendar -->
<svg viewBox="0 0 20 20" fill="currentColor">
  <path fill-rule="evenodd" d="M6 2a1 1 0 00-1 1v1H4a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V6a2 2 0 00-2-2h-1V3a1 1 0 10-2 0v1H7V3a1 1 0 00-1-1zm0 5a1 1 0 000 2h8a1 1 0 100-2H6z" clip-rule="evenodd"/>
</svg>

<!-- Soccer Ball (outline) -->
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
  <circle cx="12" cy="12" r="10"/>
  <path d="M12 2v4m0 12v4M2 12h4m12 0h4"/>
</svg>

<!-- Info -->
<svg viewBox="0 0 20 20" fill="currentColor">
  <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd"/>
</svg>
```

### Mockup-Beschreibung

```
┌─────────────────────────────────────────────────────────────────┐
│  [●] Soccer Center Bonn                                         │
│                                                                 │
│  Planer    Nutzerkonto    Buchungsübersicht          test@test  │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  [<]  09. Oktober 2025  [>]  [Heute]                           │
│                                                                 │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐                        │
│  │Alle Plätze│ │ Fußball  │ │  Beach   │                        │
│  └──────────┘ └──────────┘ └──────────┘                        │
│                                                                 │
│  Platzbelegung • Donnerstag 9. Oktober 2025 (KW 41)           │
│                                                                 │
│  ┌──────┬─────────┬─────────┬─────────┬────────┬────────┬─────┐
│  │ Zeit │ Soccer1 │ Soccer2 │ Soccer3 │ Beach1 │ Beach2 │Beach3│
│  ├──────┼─────────┼─────────┼─────────┼────────┼────────┼─────┤
│  │21:00 │  34 €   │  34 €   │  34 €   │ Gebucht│  10 €  │10 € │
│  │21:30 │  34 €   │  34 €   │ Gebucht │  10 €  │  10 €  │10 € │
│  └──────┴─────────┴─────────┴─────────┴────────┴────────┴─────┘
│                                                                 │
│  ┌─────────────────── Reservierung ───────────────────────────┐│
│  │                                                             ││
│  │  Platz               Von                 Dauer              ││
│  │  [Soccer1      ▼]    [23:00      ▼]      [1.0 h      ▼]    ││
│  │                                                             ││
│  │  für: test@test                                             ││
│  │                                                             ││
│  │  [ℹ Zeiten und Preise]  [🎈 Kinder-Geburtstag]             ││
│  │                                                             ││
│  │                                      [Jetzt Reservieren]    ││
│  └─────────────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────────────┘
```

**Besonderheiten:**
- Heller, sauberer Background
- Subtile Schatten für Tiefe
- Klare Hierarchie durch Abstände
- Professionelle, lesbare Schrift (Inter)
- Minimale, durchdachte Icons (Heroicons-Style)
- Keine auffälligen Emojis
- Business-taugliches Farbschema
- Fokus auf Usability & Accessibility

---

## 📊 Vergleichstabelle

| Kriterium | Sportlich | Futuristisch | Clean & Professional |
|-----------|-----------|--------------|---------------------|
| **Zielgruppe** | Sportler, Teams | Tech-affin, Jung | Alle Altersgruppen |
| **Professionalität** | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Modernität** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Lesbarkeit** | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Accessibility** | ⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Performance** | ⭐⭐⭐⭐ | ⭐⭐⭐ (viele Effekte) | ⭐⭐⭐⭐⭐ |
| **Wartbarkeit** | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Einzigartigkeit** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Seriosität** | ⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ |

---

## 💡 Empfehlung

### **Primär-Empfehlung: Clean & Professional**
**Gründe:**
- ✅ Breite Zielgruppe (Kinder-Geburtstage bis Firmenevents)
- ✅ Höchste Accessibility (älteren Nutzern, mobile)
- ✅ Vertrauenswürdig & seriös
- ✅ Einfach wartbar & erweiterbar
- ✅ Zeitlos (kein Redesign in 2 Jahren nötig)
- ✅ Schnelle Performance
- ✅ Businesstauglich für Soccer Center Bonn

### **Alternative: Sportlich & Dynamisch**
**Falls gewünscht:**
- Passt perfekt zum Sport-Kontext
- Energetisch & motivierend
- Immer noch professionell
- Guter Mittelweg zwischen Modern & Seriös

### **Nicht empfohlen: Futuristisch**
**Gründe:**
- ❌ Zu nischig (nicht alle mögen Cyberpunk)
- ❌ Accessibility-Probleme (dunkler Background)
- ❌ Performance-Impact durch viele Effekte
- ❌ Könnte überladen wirken
- ✅ ABER: Als Easter-Egg / Dark-Mode interessant!

---

## 🎨 Implementation-Empfehlung

### Phase 1: Clean & Professional (Primär)
```bash
# CSS-Variablen definieren
# Component-Struktur wie beschrieben
# SVG-Icons statt Emojis
# Tests auf allen Geräten
```

### Phase 2: Dark Mode (Optional)
```bash
# Futuristisches Design als Dark-Theme
# Toggle in Settings
# System-Preference-Detection
```

### Phase 3: Themes (Optional - später)
```bash
# Sportlich als Alternative-Theme
# User-Einstellung speichern
# Theme-Switcher
```

---

**Erstellt**: 2025-10-09
**Version**: 1.0.0
**Status**: Ready for Review ✅

*Wolf Business Solutions GmbH*
*Soccer Center Bonn - Design Concepts*
