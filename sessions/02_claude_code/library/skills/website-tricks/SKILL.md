---
name: website-tricks
description: Checks an existing website against 13 small interaction tricks (button press, tab indicator, number counter, expanding cards, magnetic buttons, mouse spotlight, icon morphing, expanding buttons, slide direction, animated sorting, drag and drop, interruptible animations, animated undo), says which ones apply to elements already on the page and which do not, and asks the user which to add before changing anything. Use when the user types /website-tricks, asks for interaction or motion polish, micro-interactions, or "make the site feel nicer to use".
---

# Website tricks

Thirteen small interaction details that make a page feel made by hand. They are candidates, not requirements. A trick is only worth adding where the page already has the element it improves.

## When this skill is called

Do not edit anything until the user has chosen. Follow these steps in order.

1. **Find the website.** Use the file or URL the user named. If they named none, look for the page they are working on (an `index.html`, the app's main route, or the file open in their editor). If there are several and it is unclear, ask which one.
2. **Check the current website.** Read the markup, styles and scripts. If you can open it in a browser, look at it too, on desktop and on a phone width. List the interactive elements that exist: buttons, tabs, number displays, expandable rows, lists, toggles, forms and actions that change something. Also note any motion it already has and whether it respects `prefers-reduced-motion`.
3. **Sort the 13 tricks.** For each trick, use its "Applicable when" and "Not applicable when" lines below and decide one of:
   - **Applicable**: name the exact element (with `file:line`) it would go on.
   - **Already there**: the page already does it. Say where.
   - **Not applicable**: no element on the page fits. Say what is missing, for example "no list the user can reorder".
4. **Show the result as a table** in your reply, all 13 rows, in the numbered order, with columns: trick, status, element on this page, and what would change. Keep each cell short.
5. **Ask which tricks to add.** Offer only the applicable ones as choices, using the ask-user tool with multi-select if you have one (split into several questions of up to four options if needed). Each option says the element it would change. State in the question that the not-applicable tricks are left out and why in a few words. Without an ask tool, ask in plain text and stop.
6. **Wait for the answer.** If the answer is unclear or contradicts itself, ask again in one short question rather than guessing.
7. **Add only what was chosen.** Follow the general rules below. Do not slip in other tricks or restyle the page.
8. **Check it.** Try each added trick in the browser if you can, at desktop and phone width, and with reduced motion. Report what you checked and what you could not.

## General rules for every trick

- Animate `transform` and `opacity`. Avoid animating `width`, `height`, `top` or `left` unless there is no other way.
- Keep most motion between 150 and 300 ms, using the page's existing easing curve, or one curve such as `cubic-bezier(.16,1,.3,1)`.
- Under `prefers-reduced-motion: reduce`, drop the movement and keep the change of state.
- Motion should explain where something came from or went. If it explains nothing, leave it out.
- Keep the page working without JavaScript where it worked before, and keep keyboard and screen reader behaviour at least as good as before.

## The 13 tricks

### 01 Button press

The button shrinks slightly while it is held down, so a click feels physical.

- **Applicable when:** the page has buttons or button-styled links.
- **Not applicable when:** there are no clickable controls, or they already scale on press.
- **How:** `.btn:active { transform: scale(.97) }` with a transition of about 100 ms.
- **Avoid:** scaling below about 0.95, or springing back with a bounce.

### 02 Tab indicator

One underline or highlight slides from the old tab to the new tab instead of jumping.

- **Applicable when:** the page has tabs, a segmented control, or a nav that marks the current item.
- **Not applicable when:** there is no group of options where exactly one is selected.
- **How:** one absolutely positioned bar under the row. On change, set its `transform` from the selected item's `offsetLeft`, `offsetTop` and `offsetWidth`. Recalculate on resize, font load and language change.
- **Avoid:** a border on each tab that fades in and out.

### 03 Number counter

When a number changes, it counts to the new value instead of swapping.

- **Applicable when:** a number on the page changes from user input, such as a total, price, score or count.
- **Not applicable when:** all numbers are fixed text.
- **How:** `requestAnimationFrame` from the shown value to the new one over 300 to 500 ms with ease-out. Use `font-variant-numeric: tabular-nums`. Give screen readers only the final value.
- **Avoid:** counting up on page load just for show.

### 04 Expanding cards

A card or row opens to show more, and its height grows smoothly instead of snapping.

- **Applicable when:** the page has `<details>`, accordions, FAQ rows or "show more" sections.
- **Not applicable when:** all content is always visible.
- **How:** `interpolate-size: allow-keywords` plus a transition on `details::details-content` (`block-size`, and `content-visibility … allow-discrete`). Older browsers simply snap open.
- **Avoid:** measuring heights in JavaScript when CSS can do it.

### 05 Magnetic buttons

A button leans a few pixels toward the cursor when the cursor is near it.

- **Applicable when:** there is one main call to action that should draw the eye, and the site is used with a mouse.
- **Not applicable when:** there is no single main action, or the page is mostly read on phones.
- **How:** on `pointermove`, translate the button by about 0.2 of the cursor's offset from its centre, and reset on `pointerleave`. Only under `(hover: hover) and (pointer: fine)`.
- **Avoid:** using it on more than one button, or moving it more than about 6 px.

### 06 Mouse spotlight

A soft light follows the cursor across a surface.

- **Applicable when:** there is a large, flat interactive surface where the light hints that it can be used, such as a drawing area or a big card grid.
- **Not applicable when:** surfaces are mainly reading text, or the page is mostly used on phones.
- **How:** set `--x` and `--y` on `pointermove` and draw `radial-gradient(circle at var(--x) var(--y), …)` behind the content.
- **Avoid:** coloured glowing spotlights on text. They are a strong "AI-made" tell.

### 07 Icon morphing

An icon changes shape into its next state, such as plus into minus, instead of swapping images.

- **Applicable when:** an icon toggles between two meanings: open/close, play/pause, menu/close.
- **Not applicable when:** icons never change, or the page has no icons.
- **How:** draw the icon as separate SVG lines and animate their `transform`, for example scale the vertical bar of a plus to 0 to make a minus.
- **Avoid:** rotating an icon when the new meaning is a different shape.

### 08 Expanding buttons

A button grows to hold its next state, such as "Save" widening into "Saving…" and then "Saved".

- **Applicable when:** a button starts something that takes a moment and then confirms.
- **Not applicable when:** every action is instant or navigates away.
- **How:** keep the same element, change its label, and let its width follow, using `interpolate-size` or by measuring once.
- **Avoid:** a spinner that hides the label.

### 09 Slide direction

New content slides in from the side it comes from. Going to the next item slides from the right; going back slides from the left.

- **Applicable when:** the page has tab panels, a carousel, or steps that change content in place.
- **Not applicable when:** content never changes in place.
- **How:** compare the new index with the old one, set a direction of `1` or `-1`, and play a short `translateX(direction × 24px)` with a fade on the new content.
- **Avoid:** sliding the whole panel width. A short nudge shows the direction.

### 10 Animated sorting

When a list is reordered or filtered, items glide to their new places instead of jumping.

- **Applicable when:** a list or table can be sorted, filtered or reordered by the user.
- **Not applicable when:** lists are fixed.
- **How:** FLIP: record positions, change the DOM, apply the difference as a transform, then transition it to zero. The View Transitions API does the same with less code.
- **Avoid:** animating long lists where people lose track anyway.

### 11 Drag and drop

Items can be picked up and moved, with a lifted look while dragging and a clear landing spot.

- **Applicable when:** the order of items matters to the user, such as priorities, playlists or a board.
- **Not applicable when:** the user has no reason to change any order.
- **How:** Pointer Events, not the HTML5 drag API (poor on touch). Lift with a shadow and slight scale, show a placeholder where it will land, and support the keyboard: Space to pick up, arrows to move.
- **Avoid:** drag as the only way to do something.

### 12 Interruptible animations

If the user changes their mind mid-animation, the motion reverses from where it is instead of finishing first or jumping.

- **Applicable when:** the page has anything that toggles: hover states, open/close, selected tabs, menus.
- **Not applicable when:** nothing on the page can be toggled.
- **How:** use CSS transitions (which reverse from the current value) rather than keyframe animations for state changes. With the Web Animations API, call `reverse()` or start from the computed value.
- **Avoid:** blocking input until an animation ends.

### 13 Animated undo

After a change, an "Undo" option appears, and undoing plays the change backwards so the user sees what was reverted.

- **Applicable when:** the user can change, add or delete something on the page.
- **Not applicable when:** the page has no actions that change anything.
- **How:** keep the previous state, show Undo near the result, and on click play the exit animation on what is removed before restoring.
- **Avoid:** a confirm dialog in place of undo.
