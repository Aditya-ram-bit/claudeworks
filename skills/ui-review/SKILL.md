---
name: ui-review
description: Review a UI screen, screenshot, mockup or front-end code like a senior product designer — visual hierarchy, spacing, typography, colour contrast (checked with a WCAG script), accessibility, states and copy — and return prioritised, specific fixes. Use this whenever the user shares a screenshot, Figma export, landing page, component or CSS and asks "does this look good", "review my UI", "why does this feel off", "make it look more professional", or wants design feedback before shipping, even if they don't say "review".
---

# UI Review

Most UI problems are not about taste. They are about a user who can't find the main button, can't read grey-on-grey text, or doesn't know if their click worked. This skill reviews interfaces against those concrete problems first, and leaves pure style opinions for last.

## What you can review

- **Screenshots or images** — look at them directly.
- **Code** (HTML/CSS, React, Vue, Tailwind, SwiftUI, Flutter) — read the markup and styles; pull colour values out of the CSS or theme file.
- **A live URL** — if you have a browser tool, open it and take a screenshot at desktop and mobile widths.

Ask what the screen is for and who uses it if that isn't obvious. "Sign-up page for a student budgeting app" changes what good looks like.

## Review checklist

Work through these in order. The order is roughly by how much each issue hurts real users.

### 1. Purpose and hierarchy
- In two seconds, is it clear what this screen is and what the **one main action** is?
- Is there exactly one visually dominant primary button? Competing primaries split attention.
- Does size, weight and colour follow importance (title > section heading > body > meta)?

### 2. Readability and contrast
- Run the contrast script on every important text/background pair you can identify (see below). WCAG AA needs **4.5:1** for normal text and **3:1** for large text (≥24px, or ≥18.66px bold) and for UI parts like input borders and icons.
- Body text at least 16px on the web; line length around 50–80 characters; line height about 1.4–1.6 for body text.
- Placeholder-only labels disappear when the user types — forms need real labels.

### 3. Layout and spacing
- Is spacing consistent (a scale like 4/8/12/16/24/32) or random?
- Related things closer together than unrelated things (proximity tells people what belongs together).
- Alignment: do edges line up on a grid, or are there near-misses of a few pixels?
- Does it hold up at 375px wide? Look for horizontal scroll, tiny tap targets and cramped text.

### 4. Interaction and states
- Tap/click targets at least 44×44px (24×24 minimum under WCAG 2.2).
- Every interactive element has hover, focus (visible outline!), active and disabled styles.
- Loading, empty, error and success states exist — the empty state is often the first thing a new user sees.
- Destructive actions (delete, cancel subscription) ask for confirmation or offer undo.

### 5. Accessibility basics
- Images have alt text; icon-only buttons have an accessible name (`aria-label`).
- Colour is never the only signal (errors need text or an icon too, not just red).
- Logical heading order (one `h1`, then `h2`, ...) and keyboard order that follows the visual order.
- Respect `prefers-reduced-motion` for big animations.

### 6. Copy
- Buttons say what happens: "Create account" not "Submit"; "Delete 3 files" not "OK".
- Error messages say what went wrong and how to fix it.
- Consistent words for the same thing across the screen.

### 7. Visual polish (last, and only after the above)
- Two typefaces at most; a clear type scale.
- A restrained palette: neutrals plus one accent; semantic colours for success/warning/error.
- Consistent corner radius, shadow and icon style.

## Checking contrast

Use the bundled script instead of guessing — contrast is easy to misjudge by eye, especially for light greys.

```bash
python scripts/contrast.py "#94a3b8" "#ffffff" --suggest
```

It prints the ratio, pass/fail for each WCAG level, and with `--suggest` the nearest colour of the same hue that passes AA. Use `--json` if you want to process results. Only check pairs you actually found in the code or can read reliably from the image; say when a colour from a screenshot is approximate.

## Output format

Group findings by priority so the user knows what to fix first. Every finding names **where**, **what is wrong**, **why it matters** and **the exact fix**.

```markdown
## Summary
One or two sentences: overall impression and the single most important change.

## Must fix (blocks or confuses users)
1. **Login button contrast** — white on `#60a5fa` is 2.54:1, below the 4.5:1 AA minimum, so many users can't read it in sunlight. Use `#2563eb` (5.17:1).

## Should fix (noticeably hurts the experience)
1. ...

## Nice to have (polish)
1. ...

## What's working
- 2–3 genuine strengths, so they don't get "fixed" by accident.
```

When reviewing code, give the fix as a code change (CSS value, class name, component prop), not just a description.

## Tone

Be direct and specific. "The spacing feels off" is useless; "the card padding is 12px on the left and 20px on the right — make both 16px" is a fix. Don't pad the review with praise, but do point out what works.
