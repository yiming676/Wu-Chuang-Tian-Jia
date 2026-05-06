---
name: Cyber-Celestial
colors:
  surface: '#111417'
  surface-dim: '#111417'
  surface-bright: '#37393d'
  surface-container-lowest: '#0c0e12'
  surface-container-low: '#191c1f'
  surface-container: '#1d2023'
  surface-container-high: '#282a2e'
  surface-container-highest: '#323539'
  on-surface: '#e1e2e7'
  on-surface-variant: '#c1c7ce'
  inverse-surface: '#e1e2e7'
  inverse-on-surface: '#2e3134'
  outline: '#8b9198'
  outline-variant: '#41484d'
  surface-tint: '#9accf3'
  primary: '#e1f0ff'
  on-primary: '#00344d'
  primary-container: '#a5d8ff'
  on-primary-container: '#285f80'
  inverse-primary: '#2e6385'
  secondary: '#e9c176'
  on-secondary: '#412d00'
  secondary-container: '#604403'
  on-secondary-container: '#dab36a'
  tertiary: '#f2ebff'
  on-tertiary: '#320a93'
  tertiary-container: '#d6cbff'
  on-tertiary-container: '#5d44bd'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#c9e6ff'
  primary-fixed-dim: '#9accf3'
  on-primary-fixed: '#001e2f'
  on-primary-fixed-variant: '#0c4b6c'
  secondary-fixed: '#ffdea5'
  secondary-fixed-dim: '#e9c176'
  on-secondary-fixed: '#261900'
  on-secondary-fixed-variant: '#5d4201'
  tertiary-fixed: '#e6deff'
  tertiary-fixed-dim: '#cbbeff'
  on-tertiary-fixed: '#1d0061'
  on-tertiary-fixed-variant: '#4a2ea9'
  background: '#111417'
  on-background: '#e1e2e7'
  surface-variant: '#323539'
typography:
  headline-lg:
    fontFamily: Space Grotesk
    fontSize: 40px
    fontWeight: '600'
    lineHeight: 52px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Space Grotesk
    fontSize: 28px
    fontWeight: '500'
    lineHeight: 36px
  body-lg:
    fontFamily: Manrope
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Manrope
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  container-max: 1440px
  gutter: 24px
  margin-page: 64px
  card-padding: 24px
---

## Brand & Style

This design system embodies the "Cyber-Celestial" (赛博天宫) aesthetic, merging high-end workplace productivity with ethereal, oriental mysticism. The brand personality is authoritative yet mysterious, designed to make the user feel like a high-ranking official navigating a digital heaven. 

The visual style is a specialized evolution of **Glassmorphism**. It utilizes deep, infinite backgrounds to simulate the void of space, populated by translucent, weightless "Celestial Cards" that appear to float. The emotional response is one of calm focus and "Dark Luxury," moving away from traditional corporate sterility toward a sophisticated, immersive digital sanctuary.

## Colors

The palette is anchored by **Deep Midnight Blue (#05070A)**, serving as the infinite canvas. **Ice Blue (#A5D8FF)** provides high-contrast clarity for primary actions and data, symbolizing the cold precision of AI. 

**Pale Gold (#C5A059)** is used sparingly for "Celestial" accents—specifically for rim lighting, thin borders, and premium status indicators—evoking traditional Chinese courtly elegance. **Subtle Purple Highlights (#6E56CF)** are applied to background blurs and aurora effects to add depth and a sense of cosmic energy. The hierarchy of color should always prioritize the dark background to maintain the "luxury" feel.

## Typography

This design system utilizes a high-contrast typographic hierarchy. For Western characters and numbers, **Space Grotesk** provides a technical, futuristic edge for headlines, while **Manrope** ensures professional readability for body text. 

For Chinese characters, the system defaults to **PingFang SC** (or Microsoft YaHei), emphasizing clean lines and balanced whitespace. Headlines should be set with generous tracking to feel "ethereal," while body text remains grounded and functional. Gold-tinted text is reserved exclusively for section headers or primary callouts to denote importance.

## Layout & Spacing

The layout philosophy follows a **Fixed Grid** model for primary dashboard views, centering the "Celestial Court" content within a 1440px container to create a sense of focused order. 

The spacing rhythm is generous, using an 8px base unit. High-end design requires significant whitespace (negative space) to allow the "floating" components room to breathe. Containers should feel uncrowded, with large internal padding to enhance the "glass" aesthetic without making the content feel cramped.

## Elevation & Depth

Depth is achieved through **Glassmorphism** and layering rather than traditional drop shadows.
- **Surface Level:** The base #05070A background.
- **Floating Level:** Translucent cards with a 15-20% opacity white or ice-blue fill and a high (40px+) background blur.
- **Accents:** 1px "Golden Rim" borders are applied to the top and left edges of cards to simulate a distant celestial light source.
- **Atmosphere:** Subtle, animated blue-purple aurora gradients should be placed behind primary cards to give the UI a sense of infinite physical depth. Floating 3D orbs with soft glow effects occupy the furthest Z-axis layer.

## Shapes

The design system uses a **Rounded** (0.5rem) shape language to balance the "Cyber" (sharp/technical) and "Celestial" (soft/ethereal) themes. 

Standard cards and buttons use a 0.5rem radius, while larger "Celestial Containers" may use **rounded-xl** (1.5rem) to feel more like organic, floating clouds. Interactive elements like toggle switches and selection chips should use pill-shapes to provide a clear tactile distinction from the structural UI.

## Components

- **Celestial Cards:** The core container. Must feature a frosted glass effect (backdrop-filter: blur), a 1px border with a subtle gold-to-transparent gradient, and internal padding of at least 24px.
- **Primary Buttons:** Solid Ice Blue (#A5D8FF) with dark text. On hover, they should emit a soft outer glow of the same color.
- **Secondary Buttons:** Ghost style with a thin Pale Gold border and gold text.
- **Input Fields:** Dark, semi-transparent backgrounds with a "glowing" bottom border that activates on focus.
- **Interactive Orbs:** Small, animated 3D spheres used for AI status indicators (e.g., pulsing purple when processing, steady ice blue when idle).
- **Particle Effects:** Subtle, slow-moving gold dust particles should occasionally drift across the background to reinforce the ethereal atmosphere.
- **Lists:** Items separated by thin, low-opacity horizontal lines with no side borders, emphasizing a clean, vertical flow.