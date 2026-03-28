# Client — ClimConfort

> **Contexte :** Entreprise basée à Lyon, spécialisée dans l'installation et l'entretien de systèmes de climatisation et de chauffage (CVC).

---

## ⚠️ Règle critique avant de modifier quoi que ce soit

**Lire [`ARCHITECTURE.md`](./ARCHITECTURE.md) en premier.**
Ce fichier mappe les relations entre tous les composants (tokens CSS, sections HTML, JS, SEO). Une modification sans le lire risque de casser silencieusement d'autres éléments.

---

## Stack technique

| Couche | Choix |
|---|---|
| Frontend | HTML5 sémantique, CSS3 custom properties, Vanilla JS ES6+ |
| Icons | Lucide (unpkg CDN) |
| Fonts | Plus Jakarta Sans + Manrope (Google Fonts) |
| Hébergement | **Netlify** (deploy auto depuis GitHub) |
| Versionning | **GitHub** — repo dédié `climconfort-lp` |
| Base de données | Aucune (site statique) |

---

## Fichiers clés

| Fichier | Rôle |
|---|---|
| [`ARCHITECTURE.md`](./ARCHITECTURE.md) | Cartographie complète des dépendances — **à lire avant toute modif** |
| [`landings/index.html`](./landings/index.html) | Landing page principale (production) |
| [`branding/DESIGN.md`](./branding/DESIGN.md) | Design System "Thermal Sanctuary" — source des tokens CSS |
| [`branding/moodboards/`](./branding/moodboards/) | Moodboard de référence visuelle |
| `landings/code.html` | Draft initial Tailwind (référence uniquement, ne pas modifier) |

---

## Design choices

### Palette couleurs (tokens actifs dans `index.html`)
- **Primaire :** `#1657c0` (Refined Blue)
- **Primary Container :** `#3b71db` (Vibrant Blue — CTAs, gradients)
- **Secondaire :** `#1D3557` (Navy — stats dark, grounding)
- **Surface :** `#f6fafe` (fond principal)
- **Accent Teal :** `#11A1AC`
- **Accent Yellow :** `#F7BE19` (étoiles)

### Typographie
- **Titres / Display :** `Plus Jakarta Sans` (Bold 700 / ExtraBold 800)
- **Corps / Labels :** `Manrope` (Regular 400 → Bold 700)
- **Source :** Google Fonts

### Concept directeur
"**The Thermal Sanctuary**" — éditorial haut de gamme, espaces blancs généreux, tonal layering (pas de borders 1px), glassmorphism sur la nav.

---

## Déploiement

### GitHub
```
Repo : https://github.com/Florian-digi/client-climconfort
Branch principale : main
Scope : clients/ClimConfort/ uniquement (ne pas exposer le repo parent)
```

### Netlify
```
Build command : (aucun — site statique)
Publish directory : landings/
Auto-deploy : activé sur push main
Preview URLs : activées sur chaque PR/branch
```

**Flow de travail :**
```
Modif locale → commit → push main → Netlify deploy automatique (~30s)
Feature → branch → push → Netlify preview URL → valider → merge main
```

---

## Dossiers

| Dossier | Contenu |
|---|---|
| `branding/` | Design System, moodboards, assets visuels |
| `landings/` | LP production (`index.html`) + draft de référence |
| `strategy/` | Informations client, persona, angles marché |

---

## Perf targets (à documenter post-déploiement)

| Métrique | Cible | Mesuré le | Score |
|---|---|---|---|
| PageSpeed mobile | > 90 | — | — |
| LCP | < 2.5s | — | — |
| CLS | < 0.1 | — | — |
| INP | < 200ms | — | — |

---

## Todo / Roadmap LP

- [ ] Intégrer les vraies photos client (WebP, 4:3, loading eager sur hero)
- [ ] Brancher le formulaire devis (`#devis` → outil de rdv ou Supabase)
- [ ] Intégrer Google Maps dans la section Zones
- [ ] Animer la section Hero (à traiter séparément)
- [ ] Configurer le domaine custom sur Netlify
- [ ] Soumettre sitemap à Google Search Console
- [ ] Audit PageSpeed post-déploiement
