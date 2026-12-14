---
name: re-skin-ui
description: Re-skins an existing web page or dashboard in a new visual style while keeping its layout exactly the same. Offers 28 styles to choose from (Swiss modernism, glassmorphism, neo-brutalism, editorial, retro terminal, claymorphism, and more), then changes only colour, type, borders, shadows, textures and motion. Use when the user types /re-skin-ui, asks to restyle, re-theme or re-skin a UI, wants to "try a different look" or "make it look like <style>" without moving anything around.
---

# Re-skin UI

Change how a page **looks**, never where things **are**. Same elements, same order, same sizes and positions. Only the surface changes.

## When this skill is called

Do not edit anything until the user has picked a style. Follow these steps in order.

1. **Find the page.** Use the file or URL the user named. If none, look for the page they are working on (an `index.html`, the app's main route, the file open in their editor). If there are several and it is unclear, ask which one.
2. **Read it and record the layout.** Read the markup, styles and scripts. Note the layout facts you must keep: the order of sections, the grid or flex structure, column counts, widths, heights, gaps, padding, and where every control sits. If you can open the page in a browser, take a screenshot at desktop and phone width as the "before".
3. **Check for a style guide.** If the project has a `style-guide.md` (or design tokens the user set), note its colours. In step 4, ask whether to keep those colours inside the new style or let the style bring its own.
4. **Offer the styles.** Show the catalogue from [references/styles.md](references/styles.md) as a short numbered table: number, style, one-line look. Mark the 3 or 4 you think suit this page best, with a few words on why (for example "data-heavy dashboard: Swiss, Editorial and Dark pro keep numbers readable"). Ask the user to pick one by number or name. If you have an ask-user tool, offer your recommended styles as options and let the user type any other number. They may also describe a style that is not on the list; accept it and state the tokens you will use before you start.
5. **Wait for the answer.** If it is unclear, ask one short question rather than guessing.
6. **Plan the tokens.** Before editing, write down in your reply the tokens for the chosen style, filled in for this page: background, surface, text, muted text, accent, borders, radius, shadow, fonts, and any texture or effect. Take them from the style's entry in the catalogue.
7. **Re-skin.** Apply the tokens following the rules below.
8. **Check the layout did not move.** Compare against the "before": same elements in the same places at desktop and phone width. If you can run scripts in the browser, compare the bounding boxes of the main regions before and after; any shift of more than a few pixels is a bug to fix. Also check that text contrast is readable (aim for WCAG AA) and that hover and focus states still show. Report what you checked and what you could not.

## Rules: what may change

- Colours: backgrounds, surfaces, text, borders, accents, chart colours.
- Typography: font family, weight, letter-spacing, text-transform, colour. Keep font **size and line-height** close to the original so text still fits the same boxes. If a style's font is much wider or narrower, adjust size slightly so lines wrap where they did before.
- Borders, border-radius, shadows, outlines.
- Background textures, gradients, blur, patterns, noise, when the style calls for them.
- Icon style (outline vs filled, stroke weight), as long as icons keep their size.
- Hover, focus, press and transition effects.
- Chart styling: colours, gridlines, line weights, fonts. Not the chart type or its data.

## Rules: what must not change

- The DOM structure and the order of elements. Do not add, remove or reorder sections, cards, controls or content.
- Layout properties: `display`, grid and flex settings, `width`, `height`, `margin`, `padding`, `gap`, `position` and offsets. If a style adds a thick border, compensate (for example with `box-sizing: border-box` or by shaving the same amount off padding) so the outer size does not change.
- Text content, labels, data and behaviour. Every button still does what it did.
- Breakpoints: the page still stacks the same way on small screens.

## How to apply it

- Prefer CSS only. Put the style in custom properties at `:root` (`--bg`, `--surface`, `--text`, `--muted`, `--accent`, `--border`, `--radius`, `--shadow`, `--font-body`, `--font-display`, `--font-mono`) and point the existing rules at them. Then switching styles later is one block of variables.
- If the page uses Tailwind or inline styles, change only the colour, type, border, radius, shadow and effect classes. Leave the layout classes alone.
- Load web fonts with a fallback stack, so the page still works offline.
- Decorative effects (blur, noise, scanlines, glows) go on pseudo-elements or backgrounds, never as new elements in the flow.
- Under `prefers-reduced-motion: reduce`, drop animated effects and keep the static look.
- Keep it readable. A style is a flavour, not an excuse for low contrast. If a style's typical palette fails contrast on body text, darken or lighten the text until it passes and say so.
