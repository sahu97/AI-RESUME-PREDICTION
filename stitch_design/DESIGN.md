---
name: Synthetic Intelligence Interface
colors:
  surface: '#051424'
  surface-dim: '#051424'
  surface-bright: '#2c3a4c'
  surface-container-lowest: '#010f1f'
  surface-container-low: '#0d1c2d'
  surface-container: '#122131'
  surface-container-high: '#1c2b3c'
  surface-container-highest: '#273647'
  on-surface: '#d4e4fa'
  on-surface-variant: '#b9cbbd'
  inverse-surface: '#d4e4fa'
  inverse-on-surface: '#233143'
  outline: '#849588'
  outline-variant: '#3a4a3f'
  surface-tint: '#00e290'
  primary: '#f5fff5'
  on-primary: '#003920'
  primary-container: '#00ffa3'
  on-primary-container: '#007146'
  inverse-primary: '#006d43'
  secondary: '#b8c3ff'
  on-secondary: '#002387'
  secondary-container: '#0044eb'
  on-secondary-container: '#c6cfff'
  tertiary: '#fffbff'
  on-tertiary: '#520071'
  tertiary-container: '#f7d4ff'
  on-tertiary-container: '#9f00d7'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#52ffac'
  primary-fixed-dim: '#00e290'
  on-primary-fixed: '#002111'
  on-primary-fixed-variant: '#005231'
  secondary-fixed: '#dde1ff'
  secondary-fixed-dim: '#b8c3ff'
  on-secondary-fixed: '#001355'
  on-secondary-fixed-variant: '#0035bd'
  tertiary-fixed: '#f8d8ff'
  tertiary-fixed-dim: '#ecb2ff'
  on-tertiary-fixed: '#320047'
  on-tertiary-fixed-variant: '#74009f'
  background: '#051424'
  on-background: '#d4e4fa'
  surface-variant: '#273647'
typography:
  headline-xl:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '700'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: '1.2'
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.3'
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.5'
  label-caps:
    fontFamily: Space Grotesk
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1'
    letterSpacing: 0.1em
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
  margin-mobile: 16px
  margin-desktop: 40px
---

## Brand & Style

The design system is engineered to evoke a sense of advanced intelligence, precision, and futuristic clarity. Targeted at developers, data scientists, and power users, the aesthetic balances the utilitarian minimalism of Vercel with the conversational fluidity of ChatGPT. 

The style is a hybrid of **Minimalism** and **Glassmorphism**. It utilizes a "Dark Space" philosophy where content floats on deep, atmospheric backgrounds. Visual interest is generated not through heavy textures, but through light—specifically neon "energy" gradients and subtle back-glows that suggest the processing power of an underlying AI. The emotional response should be one of calm focus, high-tech sophistication, and seamless performance.

## Colors

The palette is anchored in deep space tones to maximize contrast with glowing interactive elements.

*   **Foundation:** The primary background uses `#050816`, while elevated surfaces use `#0B1120`. 
*   **Accents:** A triad of neon colors—Electric Green (#00FFA3), Plasma Blue (#2D5BFF), and Cyber Purple (#BD00FF)—are used primarily in gradients.
*   **Gradients:** Use linear gradients (135°) for primary actions, typically transitioning from Blue to Green or Purple to Blue.
*   **Functional Colors:** Success is tied to the primary neon green, while warnings use a high-vibrancy amber and errors use a bright, neon-tinged coral.

## Typography

This design system utilizes **Inter** for its systematic, neutral reliability, ensuring that complex AI data remains legible. For a technical edge, **Space Grotesk** is introduced sparingly for labels, data points, and small eyebrow headers to lean into the futuristic theme.

Hierarchy is established through weight and color rather than just size. Primary headlines should be "Off-White" (#F8FAFC), while secondary body text should use the neutral slate (#94A3B8) to maintain a soft visual balance against the dark background.

## Layout & Spacing

The layout follows a **Fixed Grid** model for dashboard views, centering content within a 1440px max-width container to maintain elegant "Vercel-style" whitespace. 

A strict 8px base unit drives the spacing rhythm. Components are separated by generous margins (typically 32px or 48px) to prevent the UI from feeling cluttered. Content blocks use internal padding of 24px (3 units) to allow for the breathability required by a modern AI interface. Use auto-layout containers with "Space Between" logic to ensure clean alignment of navigation and action items.

## Elevation & Depth

Depth in this design system is created through **Glassmorphism** and light emission rather than traditional shadows.

1.  **Level 0 (Base):** The solid `#050816` background.
2.  **Level 1 (Cards/Panels):** Background blur (20px to 40px) with a semi-transparent fill of `#0B1120` at 60% opacity. 
3.  **Borders:** Subtle 1px solid strokes using a white or primary color at 10-15% opacity. This creates a "etched glass" effect.
4.  **Glows:** Interactive elements utilize "Ambient Glows"—diffused drop shadows using the accent colors (e.g., Green/Blue) with a 20px blur and 30% opacity to simulate light emitting from the component onto the surface below.

## Shapes

The shape language is defined by smooth, large-radius curves that soften the technical nature of the dashboard. 

Standard components (Cards, Modals) use a `1.5rem` (24px) radius. Small interactive elements (Inputs, Buttons) use a `0.5rem` (8px) radius. This contrast between the large structural containers and the smaller functional elements creates a sophisticated, modern silhouette. All borders should be center-aligned to the stroke path to maintain crispness on high-density displays.

## Components

*   **Buttons:** Primary buttons feature a vibrant gradient background (Blue to Green) with white text. Apply a `box-shadow` that matches the gradient colors to create a "bloom" effect. Secondary buttons are "Ghost" style with a 1px border and a subtle hover glow.
*   **Cards:** The centerpiece of the system. They must use `backdrop-filter: blur()` and a subtle top-to-bottom gradient border to catch the "light" from the top of the screen.
*   **Input Fields:** Deep backgrounds (#050816) with a 1px border that illuminates (changes to Primary Green/Blue) upon focus. Use Inter for input text and Space Grotesk for floating labels.
*   **Chips/Tags:** Small, pill-shaped indicators with high-saturation backgrounds at 10% opacity and solid text of the same color.
*   **AI Chat Bubble:** Use a distinct glass effect for the AI response to differentiate it from user input, which should remain a simple, low-contrast dark slate container.
*   **Status Indicators:** Small circular dots with an "inner glow" or pulse animation to indicate live AI processing or system health.