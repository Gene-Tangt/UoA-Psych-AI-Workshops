# Style catalogue

28 styles in 5 families. Each entry gives the look in one line, then starting tokens. Treat the values as a starting point and adjust them for contrast and for the page. Layout never changes, whatever the style.

| # | Style | Look in one line |
|---|---|---|
| 1 | Swiss modernism | Grid, black on white, one red, big grotesque type |
| 2 | Minimal flat | Plain fills, no shadows, lots of white |
| 3 | Material | Soft elevation shadows, bold primary colour |
| 4 | Dark pro | Near-black, thin hairlines, one cool accent |
| 5 | Scandinavian | Warm whites, muted wood and sage tones |
| 6 | Editorial | Magazine serif headlines, cream paper, rules |
| 7 | Newspaper | Broadsheet columns feel, serif, black rules |
| 8 | Academic paper | Looks typeset in LaTeX |
| 9 | Bauhaus | Primary red, yellow, blue, circles and squares |
| 10 | Art Deco | Black and gold, geometric ornament |
| 11 | Mid-century modern | Teal, mustard, orange, rounded friendly type |
| 12 | Brutalism | Raw HTML, system fonts, harsh borders |
| 13 | Neo-brutalism | Thick black outlines, hard offset shadows, bright fills |
| 14 | Memphis | Clashing pastels, squiggles, confetti shapes |
| 15 | Y2K | Chrome, iridescent, bubbly, early-web optimism |
| 16 | Vaporwave | Pink and cyan sunset, retro grids |
| 17 | Cyberpunk neon | Dark with neon glows, angled corners |
| 18 | Retro terminal | Green or amber text on black, monospace, scanlines |
| 19 | Pixel / 8-bit | Pixel font, stepped borders, game palette |
| 20 | Retro desktop | 90s OS windows: grey bevels, title bars |
| 21 | Glassmorphism | Frosted translucent panels over a colourful backdrop |
| 22 | Neumorphism | Soft extruded surfaces, same colour as background |
| 23 | Claymorphism | Puffy pastel 3D cards, inner and outer shadows |
| 24 | Skeuomorphism | Real materials: leather, paper, brushed metal |
| 25 | Blueprint | White lines on technical blue, grid paper |
| 26 | Hand-drawn | Sketchy borders, handwriting accents, paper |
| 27 | Japandi | Calm neutrals, ink black, lots of space |
| 28 | Solarpunk | Leafy greens, warm sun, organic rounded shapes |

**Good picks for data dashboards:** 1, 2, 4, 6, 8, 25, 27 (they keep numbers and charts easy to read). The others work too, but take more care with chart contrast.

---

## A. Clean and modern

### 1. Swiss modernism
Grid-led International Typographic Style: objective, asymmetric, type does the work.
- Colours: bg `#FFFFFF`, text `#111111`, muted `#6B6B6B`, accent `#E30613` (one red only), border `#111111`.
- Type: Helvetica, "Helvetica Neue", Arial, or Inter; headings bold, tight letter-spacing (-0.02em); labels small and regular.
- Shape: radius 0, no shadows, 1px or 2px black rules to separate areas.
- Details: big numbers in heavy weight, flush-left text, red used for one thing per screen.
- Avoid: gradients, rounded corners, icons with colour.

### 2. Minimal flat
- Colours: bg `#FAFAFA`, surface `#FFFFFF`, text `#1A1A1A`, muted `#8A8A8A`, accent one saturated colour (e.g. `#2563EB`), border `#EAEAEA`.
- Type: one sans (Inter, system-ui), regular and medium weights.
- Shape: radius 6–8px, no shadows, 1px light borders.
- Details: solid colour fills on buttons, no textures.
- Avoid: depth effects of any kind.

### 3. Material
- Colours: bg `#F5F5F5`, surface `#FFFFFF`, text `#212121`, muted `#757575`, primary `#3F51B5`, secondary `#FF4081`.
- Type: Roboto or system sans; medium weight on buttons, uppercase button labels optional.
- Shape: radius 4–12px; elevation shadows `0 1px 3px rgba(0,0,0,.12), 0 1px 2px rgba(0,0,0,.24)`, deeper on hover.
- Details: ripple or darken on press, filled primary buttons.

### 4. Dark pro
Sleek developer-tool look.
- Colours: bg `#0B0C0E`, surface `#141518`, text `#E6E6E6`, muted `#8B8D93`, accent `#5E6AD2` or `#3B82F6`, border `rgba(255,255,255,.08)`.
- Type: Inter or system sans; mono (JetBrains Mono, ui-monospace) for numbers.
- Shape: radius 6–8px, hairline borders, almost no shadows.
- Details: subtle hover lift in surface colour, accent only on focus and selection.

### 5. Scandinavian
- Colours: bg `#F7F4EF`, surface `#FFFFFF`, text `#2B2B2B`, muted `#8C857B`, accents sage `#8DA399`, oak `#C9A27E`, dusty blue `#7D93A8`.
- Type: rounded geometric sans (Nunito Sans, Avenir, system-ui), light and regular.
- Shape: radius 10–14px, very soft shadows `0 2px 8px rgba(0,0,0,.05)`.
- Details: calm, airy, no strong contrast except on text.

## B. Print and editorial

### 6. Editorial
- Colours: bg `#F6F1E7` (cream), text `#1C1A17`, muted `#6E665A`, accent `#9E2A2B` (deep red) or `#1F4E79`, rules `#1C1A17`.
- Type: headings serif (Playfair Display, "Libre Caslon", Georgia), body serif or neutral sans; small caps for labels.
- Shape: radius 0, thin horizontal rules instead of boxes where borders exist, no shadows.
- Details: large headline numbers in serif, italic captions.

### 7. Newspaper
- Colours: bg `#F4F1EA`, text `#111111`, muted `#555555`, accent black only, rules `#111111`.
- Type: serif throughout (Georgia, "Times New Roman", "Old Standard TT"); bold condensed headings.
- Shape: radius 0; double rules (`border-top: 3px double`) above sections; no shadows.
- Details: dateline-style small caps labels, optional faint paper grain.

### 8. Academic paper
- Colours: bg `#FFFFFF`, text `#000000`, muted `#444444`, accent `#00007F` for links only.
- Type: Latin Modern / Computer Modern ("CMU Serif"), fallback Georgia; numbers in tabular figures.
- Shape: radius 0, booktabs-style tables (thick top and bottom rule, thin mid rule, no vertical lines), no shadows.
- Details: "Figure 1." style captions in the existing caption slots, charts in greyscale plus one colour.

### 9. Bauhaus
- Colours: bg `#F2EDE4`, text `#111111`, red `#D7262B`, yellow `#F4C21F`, blue `#1B4F9C`.
- Type: geometric sans (Futura, "Josefin Sans", "Century Gothic"), bold uppercase headings.
- Shape: radius 0 or full circle; solid colour blocks; thick black lines.
- Details: decorative circles and squares in backgrounds via pseudo-elements.

### 10. Art Deco
- Colours: bg `#0E0E10`, surface `#18181B`, text `#F3E9D2`, gold `#C9A44C`, accent emerald `#1F5F4A`.
- Type: display (Poiret One, "Limelight", Cinzel) for headings, clean sans body; wide letter-spacing.
- Shape: radius 0; gold double borders; stepped or chevron corner ornaments as pseudo-elements.
- Details: symmetry, fan and sunburst patterns in backgrounds.

### 11. Mid-century modern
- Colours: bg `#F3EBDD`, text `#2E2A24`, teal `#2A7F7A`, mustard `#D9A42B`, orange `#D2642C`, olive `#7A7D3A`.
- Type: friendly geometric sans (Futura, "Jost") with a script or slab accent for headings.
- Shape: radius 12–24px or pill; flat fills, no shadows or very soft ones.
- Details: boomerang and atomic shapes as background decoration.

## C. Bold and loud

### 12. Brutalism
- Colours: bg `#FFFFFF`, text `#000000`, links `#0000EE`, accent `#FFFF00` for highlights.
- Type: system default (Times, Arial, Courier); mixed sizes allowed but keep the original sizes.
- Shape: radius 0, 2–3px solid black borders, no shadows.
- Details: underlined links, raw form controls, visible structure.

### 13. Neo-brutalism
- Colours: bg `#FFF4E0`, text `#000000`, fills `#FFDE59`, `#FF6B6B`, `#4ECDC4`, `#A388EE`.
- Type: bold grotesque (Space Grotesk, "Archivo Black", Inter 800).
- Shape: radius 0–8px, 2–3px black borders, hard offset shadow `4px 4px 0 #000`.
- Details: press moves the element into its shadow (`translate(4px,4px)`, shadow 0).
- Layout note: borders and shadows must not change outer sizes; compensate in padding.

### 14. Memphis
- Colours: bg `#FFF8E7`, pink `#FF6FB5`, yellow `#FFD23F`, teal `#3BCEAC`, purple `#7B5CFF`, black `#111111`.
- Type: bold rounded sans (Poppins, "Fredoka"), playful headings.
- Shape: mixed radius, black outlines, patterned backgrounds (dots, zigzags, squiggles) via SVG backgrounds.

### 15. Y2K
- Colours: bg silver gradient `#E8ECF1 → #C9D1DB`, text `#1B1F3B`, accents iridescent `#9AE6FF`, `#FF9AF5`, `#C3FF9A`.
- Type: rounded techno (Orbitron, "Michroma") for headings, sans body.
- Shape: radius pill or 16px; chrome-like gradients and glossy highlights on buttons.
- Details: star sparkles and bubble shapes as decoration.

### 16. Vaporwave
- Colours: bg `#1A0B2E`, surface `#2B1352`, text `#FDF0FF`, pink `#FF71CE`, cyan `#01CDFE`, purple `#B967FF`.
- Type: display serif or retro sans for headings; wide letter-spacing.
- Shape: radius 0–4px; sunset gradient backgrounds; perspective grid as a background image.

### 17. Cyberpunk neon
- Colours: bg `#07070C`, surface `#0F0F1A`, text `#E0F7FF`, neon cyan `#00F0FF`, magenta `#FF2A6D`, yellow `#F5E400`.
- Type: condensed techno (Rajdhani, "Orbitron"), mono for numbers.
- Shape: clipped corners (`clip-path` polygon), glowing borders `0 0 8px` in neon.
- Details: subtle glitch on hover, off under reduced motion.

### 18. Retro terminal
- Colours: bg `#0A0F0A`, text `#33FF66` (green) or `#FFB000` (amber), muted at 60% opacity.
- Type: monospace only (VT323, "IBM Plex Mono", ui-monospace).
- Shape: radius 0; borders drawn as 1px solid in the text colour; no shadows except text glow `0 0 4px`.
- Details: scanlines via repeating-linear-gradient overlay; blinking caret on inputs.

### 19. Pixel / 8-bit
- Colours: bg `#1D2B53`, text `#FFF1E8`, accents `#FF004D`, `#00E436`, `#FFA300`, `#29ADFF` (16-colour game palette).
- Type: pixel font ("Press Start 2P", "VT323"); keep sizes, it is wide, so check wrapping.
- Shape: stepped pixel borders with box-shadow, radius 0, `image-rendering: pixelated`.

### 20. Retro desktop
90s operating system windows.
- Colours: bg `#008080` (teal desktop), surface `#C0C0C0`, text `#000000`, title bar `#000080` with white text.
- Type: "MS Sans Serif" look via Tahoma, Arial, 12–13px bold labels.
- Shape: radius 0; bevelled borders (light top-left, dark bottom-right); pressed buttons invert the bevel.
- Details: existing card headers become title bars.

## D. Depth and material

### 21. Glassmorphism
- Colours: backdrop vivid gradient (e.g. `#4F46E5 → #EC4899 → #F59E0B`) on the page background; surfaces `rgba(255,255,255,.15)`; text `#FFFFFF` or very dark on light glass; border `rgba(255,255,255,.3)`.
- Type: clean sans (Inter, SF Pro, system-ui).
- Shape: radius 16–24px; `backdrop-filter: blur(16px) saturate(1.4)`; soft shadow `0 8px 32px rgba(0,0,0,.2)`.
- Details: provide a solid fallback when `backdrop-filter` is unsupported. Check text contrast on every panel.

### 22. Neumorphism
- Colours: bg and surface the same, e.g. `#E0E5EC`; text `#3D4451`; accent `#6C63FF`.
- Type: rounded sans (Nunito, Poppins).
- Shape: radius 16–20px; shadows `9px 9px 16px #A3B1C6, -9px -9px 16px #FFFFFF`; pressed state uses inset shadows.
- Details: low contrast by nature, so keep text and focus rings strong.

### 23. Claymorphism
- Colours: bg `#F0F4FF`, pastel surfaces `#FFD6E0`, `#C9F2E3`, `#D9D2FF`, `#FFF1C1`; text `#2D2A4A`.
- Type: rounded bold sans (Fredoka, Nunito).
- Shape: radius 24–32px; outer shadow `8px 8px 16px rgba(0,0,0,.12)` plus inner shadows `inset -6px -6px 12px rgba(0,0,0,.08), inset 6px 6px 12px rgba(255,255,255,.7)`.

### 24. Skeuomorphism
- Colours: depend on the material: leather `#5A3A22`, paper `#F8F1E0`, metal `#B8BCC2 → #8E939A`.
- Type: classic serif or humanist sans, embossed headings via text-shadow.
- Shape: radius 6–10px; layered gradients, inner highlights, stitched borders (`border: 2px dashed`) on leather.
- Details: buttons look physical and depress on click.

## E. Soft and organic

### 25. Blueprint
- Colours: bg `#1E4A8C`, grid lines `rgba(255,255,255,.12)`, text `#FFFFFF`, muted `#BFD2F0`, accent `#FFD84D`.
- Type: technical mono or condensed sans (IBM Plex Mono, "Roboto Condensed"), uppercase labels.
- Shape: radius 0; 1px white borders, dashed for secondary; background grid via two repeating-linear-gradients.
- Details: charts as white lines, annotation-style labels.

### 26. Hand-drawn
- Colours: bg `#FBF8F1` (paper), text `#2B2B2B`, accents marker yellow `#FFE66D`, red pen `#E63946`, blue pen `#1D3557`.
- Type: handwriting for headings only (Caveat, "Patrick Hand"), readable sans or serif body.
- Shape: wobbly borders via `border-radius: 255px 15px 225px 15px / 15px 225px 15px 255px`, 2px dark strokes.
- Details: highlighter effect on key numbers via a background gradient.

### 27. Japandi
- Colours: bg `#F4F0EA`, surface `#FBF9F6`, text `#1F1F1F`, muted `#8A8378`, accents clay `#B07D62`, moss `#6B7255`.
- Type: light serif headings (Cormorant, "Noto Serif JP") with a quiet sans body.
- Shape: radius 2–4px, hairline borders, no shadows.
- Details: restraint; accent used once or twice per screen.

### 28. Solarpunk
- Colours: bg `#F4F7EC`, surface `#FFFFFF`, text `#1F3324`, greens `#4C8C4A`, `#A3C46C`, sun `#F2B134`, sky `#8EC5D6`.
- Type: friendly humanist sans (Nunito, "Lexend"), optional rounded serif headings.
- Shape: radius 16–24px, soft shadows, leaf or wave motifs as background SVG.
- Details: warm and hopeful; charts in greens and gold.
