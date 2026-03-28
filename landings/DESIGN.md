# Design System Document

## 1. Overview & Creative North Star: "The Thermal Sanctuary"

This design system is engineered to elevate the technical expertise of HVAC installation into a high-end, editorial digital experience. Moving away from the cluttered, "utility" look common in the industry, our Creative North Star is **"The Thermal Sanctuary."** 

This concept balances the precision of engineering with the sensory comfort of a perfectly tempered home. We achieve this through a "High-End Editorial" lens: utilizing expansive white space, intentional asymmetry in layout, and sophisticated layering that mimics the transparency and purity of air. By treating every landing page section as a curated gallery piece rather than a grid of information, we establish immediate authority and trust for premium Google Ads traffic.

---

## 2. Colors: Tonal Depth & Atmospheric Transitions

The color palette is built on high-contrast functionality, using light and dark to represent the balance of thermal control.

### Core Tokens
- **Primary:** `#1657c0` (Refined Blue) - For core brand elements.
- **Primary Container:** `#3b71db` (Vibrant Blue) - Used for primary CTAs and active states.
- **Secondary:** `#1D3557` (Navy/On-Secondary-Fixed) - For grounding elements and deep contrast.
- **Surface:** `#f6fafe` (Light Gray/Blue tint) - The primary canvas.

### The "No-Line" Rule
To maintain a premium, architectural feel, **1px solid borders are strictly prohibited for sectioning.** Boundaries must be defined through background color shifts. For example, a "Hero" section using `surface` might transition into a "Features" section using `surface-container-low`.

### Surface Hierarchy & Nesting
Treat the UI as a physical stack of materials. 
- Use `surface-container-lowest` (#ffffff) for high-importance cards.
- Place these on a `surface-container-low` (#f0f4f8) background. 
This "stacked paper" effect creates depth without the visual noise of outlines.

### The "Glass & Gradient" Rule
To symbolize air and temperature, incorporate Glassmorphism. Floating navbars or info-overlay cards should use semi-transparent surface colors with a `20px` backdrop-blur. 
- **Signature Gradient:** For main hero backgrounds or high-converting buttons, use a subtle linear gradient: `primary-container` (#3b71db) to `primary` (#1657c0).

---

## 3. Typography: Editorial Authority

We use a high-contrast pairing to distinguish between technical precision and welcoming comfort.

- **Display & Headlines (Poppins Bold / Plus Jakarta Sans):** These are our "anchors." By using large `display-lg` (3.5rem) sizes with tight letter spacing, we create an editorial look that feels like a premium lifestyle magazine.
- **Body & Labels (Montserrat / Manrope):** Chosen for its geometric clarity. It provides a technical, clean feeling that suggests professional reliability.

**Hierarchy Strategy:** 
Use `headline-lg` for value propositions (e.g., "Perfect Climate, Zero Effort") and `body-lg` for descriptive text. The significant jump in scale between headlines and body text is intentional—it forces the eye to focus on the core message first.

---

## 4. Elevation & Depth: Tonal Layering

Traditional shadows are often too heavy for a "modern, clean" aesthetic. We utilize **Tonal Layering.**

- **The Layering Principle:** Depth is achieved by "stacking" the surface-container tiers. A `surface-container-highest` element sitting on a `surface` background provides enough contrast to imply elevation without a single pixel of shadow.
- **Ambient Shadows:** For floating elements (like a "Request Quote" modal), use an extra-diffused shadow: `box-shadow: 0 12px 40px rgba(29, 53, 87, 0.08)`. Note the use of the Navy color (#1D3557) in the shadow to keep it "cool" and integrated with the brand.
- **The "Ghost Border" Fallback:** If a border is required for accessibility, use the `outline-variant` token at **15% opacity**. It should be felt, not seen.

---

## 5. Components: Precision & Fluidity

### Buttons (The "Pill" Standard)
All buttons utilize a `50px` radius for a friendly, modern touch.
- **Primary:** `primary-container` background with `on-primary` text. Use the Signature Gradient on hover.
- **Secondary:** `surface-container-lowest` with a `1px` Ghost Border in `primary`.
- **Tertiary:** Transparent background, `primary` text, underlined only on hover.

### Cards & Sections
- **Radius:** All cards must use the `12px` (sm) or `1rem` (default) roundedness scale.
- **Content Separation:** Forbid divider lines. Use `spacing-12` (3rem) or `spacing-16` (4rem) of vertical white space to separate card content.

### Floating Feature Chips
Small chips used to highlight specific perks (e.g., "Certified RGE," "Lyon 6e").
- **Style:** Pill-shaped, `surface-container-high` background, `label-md` typography.

### Thermal Interaction Inputs
Text fields should use a `surface-container-lowest` background with a subtle `2px` bottom-only border in `primary` when focused, maintaining the "no-box" editorial feel.

---

## 6. Do's and Don'ts

### Do:
- **Asymmetric Imagery:** Place a large, high-quality image of a sleek AC unit or heat pump partially overlapping two background color blocks to break the "grid" feel.
- **White Space as Luxury:** Allow for generous breathing room (`spacing-24`) between major sections.
- **Iconography:** Use the themes of thermal comfort (Snowflakes/Flames) as subtle, low-opacity background watermarks rather than just small icons.

### Don't:
- **No Heavy Shadows:** Avoid standard black drop shadows; they look "cheap" and dated.
- **No 100% Opaque Borders:** High-contrast lines create visual "fences" that stop the user's flow. 
- **No Centered Paragraphs:** Keep body text left-aligned to maintain the editorial "column" feel, which increases readability for technical info.

---

*This design system is a living framework. Every element must serve the dual purpose of technical professionality and welcoming comfort.*