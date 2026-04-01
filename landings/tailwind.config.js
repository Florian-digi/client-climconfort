/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./index-test-local.html"],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        "surface-bright": "#f7f9fb",
        "surface-dim": "#d8dadc",
        "inverse-on-surface": "#eff1f3",
        "on-error": "#ffffff",
        "surface-container-high": "#e6e8ea",
        "background": "#f7f9fb",
        "on-secondary-fixed-variant": "#005228",
        "outline-variant": "#c3c6ce",
        "surface": "#f7f9fb",
        "secondary-fixed": "#6bfe9c",
        "on-primary-fixed": "#011d35",
        "secondary-container": "#6bfe9c",
        "on-secondary-container": "#00743a",
        "on-tertiary-fixed": "#171c1f",
        "on-error-container": "#93000a",
        "error": "#ba1a1a",
        "surface-tint": "#49607c",
        "secondary": "#006d37",
        "on-secondary": "#ffffff",
        "primary-fixed": "#d1e4ff",
        "on-tertiary-container": "#8b9094",
        "on-surface": "#191c1e",
        "surface-container-highest": "#e0e3e5",
        "on-secondary-fixed": "#00210c",
        "on-primary-fixed-variant": "#314863",
        "on-surface-variant": "#43474d",
        "primary": "#00152a",
        "surface-container-lowest": "#ffffff",
        "tertiary-fixed-dim": "#c3c7cb",
        "error-container": "#ffdad6",
        "on-tertiary": "#ffffff",
        "on-background": "#191c1e",
        "surface-container-low": "#f2f4f6",
        "surface-variant": "#e0e3e5",
        "inverse-primary": "#b0c9e8",
        "on-tertiary-fixed-variant": "#43474b",
        "secondary-fixed-dim": "#4ae183",
        "tertiary-container": "#24292c",
        "outline": "#74777e",
        "tertiary": "#101517",
        "inverse-surface": "#2d3133",
        "on-primary-container": "#7a92b0",
        "on-primary": "#ffffff",
        "primary-fixed-dim": "#b0c9e8",
        "tertiary-fixed": "#dfe3e7",
        "primary-container": "#102a43",
        "surface-container": "#eceef0"
      },
      fontFamily: {
        "headline": ["Manrope"],
        "body": ["Inter"],
        "label": ["Inter"]
      },
      borderRadius: {
        "DEFAULT": "0.25rem",
        "lg": "0.5rem",
        "xl": "0.75rem",
        "full": "9999px"
      }
    }
  },
  plugins: [
    require('@tailwindcss/forms'),
    require('@tailwindcss/container-queries'),
  ]
}
