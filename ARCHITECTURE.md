# Architecture — ClimConfort Landing Page

> **Règle d'or** : Lire ce fichier avant toute modification. Le mettre à jour après chaque changement significatif.
> Toute modification d'un **token de design** ou d'une **section HTML** peut avoir un effet de cascade sur les éléments qui en dépendent — voir les colonnes "Dépendants".

---

## Vue d'ensemble

Landing Page statique (HTML5 / CSS3 / Vanilla JS) sans framework. Architecture en couches :

```
Design Tokens (CSS :root)
        ↓
   Composants CSS (boutons, cards, chips...)
        ↓
   Sections HTML (hero, services, FAQ...)
        ↓
   Comportements JS (accordion, scroll reveal, Lucide icons)
        ↓
   Intégrations externes (Lucide CDN, Google Fonts, Schema.org)
```

**Fichier principal** : `landings/index.html`
**Design system source** : `branding/DESIGN.md`
**Moodboard** : `branding/moodboards/moodboard_pristine_air_png_1774714273963.png`

---

## 1. Design Tokens (`:root` CSS)

> **Zone de risque maximal** : tout changement ici se propage à l'ensemble de la page.

### Palette

| Token | Valeur | Utilisé par |
|---|---|---|
| `--color-primary` | `#1657c0` | Boutons, icônes, liens, bordure testimonial, section-label |
| `--color-primary-container` | `#3b71db` | Gradient CTA, stat-card--blue, nav bouton, service-card hover |
| `--color-secondary` | `#1D3557` | stat-card--dark, footer possible |
| `--color-surface` | `#f6fafe` | `<body>` background |
| `--color-surface-low` | `#f0f4f8` | Section services, FAQ, nav hover |
| `--color-surface-lowest` | `#ffffff` | Cards blanches, nav, footer |
| `--color-surface-container` | `#eaeef2` | Hero img placeholder, local map |
| `--color-surface-high` | `#e4e9ed` | Chips default, hero__img-frame |
| `--color-on-surface` | `#171c1f` | Texte principal, titres |
| `--color-on-surface-variant` | `#424653` | Corps de texte, labels, sous-titres |

### Gradients

| Token | Valeur | Utilisé par |
|---|---|---|
| `--gradient-cta` | `135deg, primary-container → primary` | `.btn-primary`, `.stat-card--blue`, `.cta__box`, `.service-card::after`, `.mobile-tel` |
| `--gradient-hero` | `160deg, #ebf3ff → #e8effd → surface` | Section `.hero` background |

**⚠️ Relation cascade** : Modifier `--color-primary` ou `--color-primary-container` change simultanément les boutons CTA, les icônes, la bordure du testimonial, les service-cards au hover, le mobile-tel, et les stat-cards bleues.

### Typographie

| Token | Valeur | Utilisé par |
|---|---|---|
| `--font-display` | `Plus Jakarta Sans` | `.t-display`, `.t-headline`, `.nav__logo`, `.stat-card__value`, titres de cards |
| `--font-body` | `Manrope` | `<body>`, boutons, labels, corps de texte |

**Dépendance externe** : les deux fonts sont chargées via Google Fonts CDN (`fonts.googleapis.com`). Si la connexion échoue, le fallback est `system-ui, sans-serif`. Utiliser `font-display: swap` (déjà en place).

---

## 2. Composants CSS réutilisables

### `.btn` (5 variantes)

| Variante | Background | Utilisé dans |
|---|---|---|
| `.btn-primary` | `--gradient-cta` | Hero CTA, Nav desktop |
| `.btn-outline` | Blanc + border primary 22% | Hero secondaire |
| `.btn-white` | `#fff` | Section CTA finale (sur fond bleu) |
| `.btn-ghost-white` | Blanc 12% + border blanc | Section CTA finale (tel) |
| Nav devis (inline style) | `.btn-primary` réduit | Nav mobile-friendly |

**Règle commune à toutes les variantes** : `min-height: 52px`, `border-radius: var(--radius-pill)` — respecte la loi de Fitts (cible 44px min). Ne pas réduire ces valeurs.

### `.chip` (2 variantes)

| Variante | Utilisé dans |
|---|---|
| `.chip` (neutre) | Chips hero (Devis 48h, Lyon 30km, 5/5 Google) |
| `.chip-primary` | Badge RGE hero eyebrow |

### `.service-card`

**Mécanisme hover** : un pseudo-élément `::after` avec `--gradient-cta` en `opacity: 0` passe à `opacity: 1` au hover. Tout le contenu textuel à l'intérieur transite vers `color: #fff`.

**Dépendants internes** :
- `.service-card__icon` → `background` + `color` transitent
- `.service-card__title` → `color` transite
- `.service-card__desc` → `color` transite
- `.service-card__list li` + `li svg` → `color` transitent
- `.service-card__link` → `color` + `gap` transitent

**⚠️** Si tu ajoutes un élément enfant dans `.service-card__inner`, penser à lui ajouter une règle de transition `color` pour le hover blanc.

### `.stat-card` (3 variantes)

| Variante | Background | Texte |
|---|---|---|
| Default | `surface-lowest` (blanc) | `on-surface` |
| `--blue` | `--gradient-cta` | `#fff` |
| `--dark` | `--color-secondary` (navy) | `#fff` |

**Animations** : toutes les `.stat-card` portent la classe `.reveal` → apparition au scroll via `IntersectionObserver` avec `transition-delay` croissant (0 / 0.08s / 0.16s / 0.24s).

---

## 3. Sections HTML — Relations et Dépendances

### Vue d'ensemble structurelle

```
<header>
  └── <nav class="nav">              ← position: fixed, z-index: 100
<main>
  ├── <section class="hero">         ← padding-top: 72px + sp-16 (compense la nav fixe)
  ├── <section class="trust-bar">    ← pas de relation directe avec hero
  ├── <section class="stats">        ← ancre #stats-title (sr-only)
  ├── <section class="services">     ← ancre #services (nav link)
  ├── <section class="local">        ← ancre #zones (nav link)
  ├── <section class="faq">          ← Schema.org FAQPage (JSON-LD dans <head>)
  └── <section class="cta">          ← ancre #devis (nav + tous les CTA primaires)
<footer>
<a class="mobile-tel">               ← position: fixed, z-index: 200
```

### Nav fixe

- **Hauteur** : ~72px (padding 16px × 2 + contenu)
- **Dépendants** : `.hero` a un `padding-top: calc(72px + var(--sp-16))`. Si la hauteur de la nav change, **mettre à jour ce calcul** pour éviter que le hero soit coupé.
- **z-index** : 100. Le `.mobile-tel` est à 200. Ne pas dépasser 99 pour les éléments de contenu normaux.
- **Glassmorphism** : `backdrop-filter: blur(20px)` — fonctionne sur Chrome/Safari/Firefox récents. Prévoir fallback `background: rgba(246, 250, 254, 0.95)` si besoin.

### Hero

- **Placeholder image** : `hero__img-frame` utilise `aspect-ratio: 4/3` pour réserver l'espace et éviter le CLS. Quand la vraie photo sera intégrée, conserver `width` et `height` explicites sur `<img>` + `loading="eager"` (LCP critique).
- **Orbes décoratifs** : `.hero__orb-a` et `.hero__orb-b` sont `aria-hidden="true"`, position absolute, `pointer-events: none`. Ils n'affectent pas le layout.
- **Floating card** `.hero__card` : `position: absolute; bottom: -24px; right: -16px` — déborde visuellement du `hero__img-frame`. Vérifier sur mobile que ça ne crée pas d'overflow horizontal. Sur mobile (< 1024px), la grille est en colonne, la card peut se retrouver hors viewport — prévoir un media query si besoin.

### Trust Bar

- Aucune dépendance fonctionnelle avec les autres sections.
- Les étoiles Lucide utilisent `style="fill: currentColor"` — si Lucide ne charge pas, les icônes seront vides (texte fallback possible).

### Stats

- `.reveal` sur chaque carte : dépend du JS `IntersectionObserver`. Si JS désactivé, les cartes restent invisibles (opacity: 0). **Solution** : les classes `.reveal` sont ajoutées en CSS mais `is-visible` est toggleé par JS — envisager de rendre les cartes visibles par défaut et d'appliquer l'animation uniquement quand JS est actif (voir section JS).

### Services (id: `services`)

- Lié à la nav via `href="#services"` et aux CTA (tous les `.service-card__link` pointent vers `#devis`).
- Les 3 cards sont identiques en structure. Ajouter / supprimer une card ne casse rien d'autre.

### Local / Zones (id: `zones`)

- Map placeholder : bloc statique, pas de dépendance. L'intégration Google Maps (future) ne nécessitera qu'un remplacement du `<div class="local__map">`.
- `.testimonial` : aucune dépendance externe. Texte modifiable librement.

### FAQ (Schema.org)

**Double dépendance** :
1. **HTML** : accordion géré par JS (classe `is-open` + `aria-expanded`)
2. **JSON-LD** : données FAQ dans `<script type="application/ld+json">` dans `<head>`

**⚠️ Règle de synchronisation** : Si tu modifies une question/réponse FAQ dans le HTML, **mettre à jour également le JSON-LD** dans `<head>` pour rester cohérent pour les moteurs (Schema.org, Google Ads Quality Score). Ces deux endroits ne sont pas liés automatiquement.

### CTA Final (id: `devis`)

- Ancré par : nav mobile "Devis gratuit", tous les `.btn-primary` du hero, tous les `.service-card__link`.
- Le bouton "Demander mon devis gratuit" pointe actuellement vers `href="#"` — **à brancher** sur le formulaire ou l'outil de prise de rdv client.

### Mobile Tel (`.mobile-tel`)

- `display: none` sur ≥ 768px via media query.
- `body { padding-bottom: 80px }` sur < 768px pour que le bouton ne masque pas le bas du footer.
- **Dépendance** : si la hauteur du bouton change (actuellement `min-height: 52px`), ajuster le `padding-bottom` sur body.

---

## 4. Comportements JavaScript

### Lucide Icons

- **Chargement** : `<script src="https://unpkg.com/lucide@latest" defer>`
- **Init** : appelé à `DOMContentLoaded` ET `load` (double sécurité si defer tarde).
- **Dépendants** : toutes les balises `<i data-lucide="...">` dans la page. Si Lucide ne charge pas (CDN down), les icônes sont vides — les labels texte adjacents restent lisibles.
- **⚠️** : Si tu ajoutes une icône Lucide après init (injection dynamique), rappeler `lucide.createIcons()`.

### FAQ Accordion

- **Mécanisme** : toggle classe `is-open` sur `.faq-item`, `aria-expanded` sur le bouton.
- **Comportement** : ferme tous les items avant d'ouvrir le cliqué (Loi de Hick — focus unique).
- **Dépendants CSS** : `.faq-item.is-open .faq-item__icon` (rotation 45°) + `.faq-item.is-open .faq-item__body` (max-height 320px).
- **Accessibilité** : `aria-expanded` + `aria-controls` déjà en place.

### Scroll Reveal

- **Mécanisme** : `IntersectionObserver` ajoute `.is-visible` aux `.reveal` quand ils entrent dans le viewport.
- **Respect motion** : si `prefers-reduced-motion: reduce`, toutes les `.reveal` reçoivent `.is-visible` immédiatement (sans animation).
- **Éléments animés** : `.stat-card`, `.service-card`, `.faq-item`, `.local .reveal`, `.testimonial`.
- **⚠️ Problème potentiel** : les `.reveal` ont `opacity: 0` en CSS. Si JS est bloqué ou lent, le contenu reste invisible. Pour corriger proprement, envisager d'appliquer `opacity: 0` uniquement via JS (`el.classList.add('reveal')`) et non en CSS statique.

---

## 5. Intégrations externes

| Service | Usage | Fallback si indisponible |
|---|---|---|
| Google Fonts (googleapis.com) | Plus Jakarta Sans + Manrope | `system-ui, sans-serif` |
| Lucide Icons (unpkg.com) | Toutes les icônes SVG | Icônes vides (texte reste lisible) |
| Google Maps (future) | Section Local — carte | Placeholder texte actuel |
| Formulaire devis (future) | CTA #devis | Lien tel: en fallback |

---

## 6. SEO & Performances

### Schema.org (JSON-LD dans `<head>`)

| Type | Fichier | Relation |
|---|---|---|
| `LocalBusiness` | `<head>` JSON-LD | Indépendant du HTML — à synchroniser avec les infos de contact du footer |
| `FAQPage` | `<head>` JSON-LD | **Doit être synchronisé** avec les questions/réponses `.faq-item` dans le HTML |

### Core Web Vitals — Points de vigilance

| Métrique | Risque actuel | Solution en place |
|---|---|---|
| **LCP** | Hero image placeholder | `aspect-ratio` réservé + `loading="eager"` commenté pour la future photo |
| **CLS** | `hero__img-frame` sans dimensions fixes | `aspect-ratio: 4/3` sur desktop, `height: 500px` sur `≥1024px` |
| **INP** | Animations CSS + JS scroll reveal | `prefers-reduced-motion` respect + transitions courtes (180–300ms) |

---

## 7. Déploiement

| Outil | Usage |
|---|---|
| **GitHub** | Versionning, historique, branches de feature |
| **Netlify** | Deploy automatique sur push `main`, preview URLs par branch, CDN global |

**Scope du repo** : uniquement `clients/ClimConfort/` — ne pas exposer le système parent (`antigravity-web-system`) dans le repo client.

**GitHub** : `https://github.com/Florian-digi/client-climconfort`

**Dossier de publication Netlify** : `landings/`
**Fichier d'entrée** : `landings/index.html`

---

## 8. Décisions architecturales (ADR)

| # | Décision | Raison |
|---|---|---|
| 1 | Zéro framework CSS (pas de Tailwind) | Performance PageSpeed mobile — Tailwind CDN = 30KB+ bloquant, CSS custom < 10KB |
| 2 | Tokens CSS dans `:root` | Modification globale en 1 ligne, respect du Design System "Thermal Sanctuary" |
| 3 | `aspect-ratio` sur hero image | Réserve l'espace avant chargement photo → CLS = 0 |
| 4 | `IntersectionObserver` pour scroll reveal | Natif, zéro lib, performance optimale |
| 5 | `defer` sur Lucide script | Ne bloque pas le parsing HTML → LCP amélioré |
| 6 | JSON-LD Schema.org séparé du HTML | Google préfère JSON-LD inline ; FAQPage + LocalBusiness boostent Quality Score Google Ads |
| 7 | Mobile tel fixe bottom-left | Loi de Fitts — cible toujours accessible, zone naturelle du pouce gauche |
| 8 | `prefers-reduced-motion` global | Accessibilité + conformité WCAG 2.1 AA |

---

## 9. Checklist avant chaque modification

- [ ] Ai-je lu les **Dépendants** du composant que je modifie ?
- [ ] Si je change un **token de couleur** → vérifier visuellement les 5 zones qui l'utilisent
- [ ] Si je modifie la **FAQ HTML** → mettre à jour le JSON-LD correspondant dans `<head>`
- [ ] Si je modifie la **hauteur de la nav** → ajuster `padding-top` du hero
- [ ] Si j'ajoute une **nouvelle icône Lucide** → vérifier que `lucide.createIcons()` est bien appelé après
- [ ] Si je modifie le **bouton mobile-tel** → vérifier `padding-bottom` du body sur mobile
- [ ] Après déploiement → tester PageSpeed Insights (cible : > 90 mobile)
