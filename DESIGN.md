# DESIGN

## World

A cold instrument panel on a dark sea. Blue blizzard (`#ace5ee`) is the only
warmth the page allows itself; everything else is deep water, hairlines, and
monospace metadata. Technical, but quiet — a security engineer's desk, not a
hacker movie.

Mode: **Experience** — the work leads; the interface steps back.

## Palette

| Token | Hex | Use |
| --- | --- | --- |
| `--night-900` | `#04121a` | page base |
| `--night-950` | `#020a0e` | deepest wash, footer edge |
| `--night-850` | `#061821` | readout panel fill |
| `--ice-200` | `#ace5ee` | **signature**: accent, italic emphasis, status |
| `--ice-100` | `#ddf5fa` | links, values inside panels |
| `--ice-300` | `#78d3e3` | subheads, arrows |
| `--ice-400` | `#45b6cb` | section numerals |
| `--paper` | `#e9f6f9` | primary text |
| `--muted` | `#a9c6cf` | body copy |
| `--dim` | `#8bacb7` | metadata |
| `--faint` | `#7c9aa5` | quietest labels (still ≥ 6:1 on base) |

Rules:

- One accent family. No second hue anywhere, including illustration and icons.
- Contrast floor: 4.5:1 for text under 18 px. Verified for every token above on
  both `--night-900` and `--night-850`.
- Hairlines are `rgba(172, 229, 238, .13)`; stronger rules `.26`. Structure
  comes from lines and space, never from boxes and shadows.

## Type

- **Archivo** (variable, self-hosted): headlines, prose. Tight tracking on
  display sizes (`-0.032em`), never tight on body.
- **JetBrains Mono** (variable, self-hosted): metadata, labels, numerics,
  links, the readout panel. Slashed zero on.
- Scale: display `clamp(2.05rem, 5.4vw, 4.05rem)` at weight 600, section
  titles `clamp(1.35rem, 2.4vw, 1.65rem)`, body `1rem`, metadata `0.75rem`.
- Italic is reserved for one idea per page (the emphasis inside the headline).

## Layout

- Single 68 rem shell, gutters `clamp(1.25rem, 4.5vw, 3.25rem)`.
- Hero: 1.5 / 0.85 split, bottom-aligned, so the readout panel sits level with
  the location line instead of floating at the top.
- Work: three-column rows (index / body / aside), never cards. Rows scan fast
  and keep the page short.
- Sections are separated by a single hairline and `clamp(4.5rem, 9vw, 8rem)`
  of air. No background blocks, no cards, no dividers with labels.

## Motion

- One authored moment: the four readout rows cascade in on load (550 ms,
  6 px rise, 70 ms apart). Nothing else enters on scroll.
- Hovering one project quiets the others to 50% (`:has`), so the eye stays on
  one row.
- A single blinking caret in the readout; nothing else loops.
- Header navigation stays visible on phones as a second, quiet row.
- `prefers-reduced-motion` removes transitions, reveals, and the caret blink.
- Content is painted immediately: no reveal gates the LCP.

## Bans

- No logo walls, no skill bars, no percentages.
- No gradients on text, no glassmorphism, no drop shadows.
- No stock photos, no avatar ring, no animated background canvases.
- No modal, no cookie banner, no newsletter, no chat bubble.
- No third-party fonts, analytics, or embeds.

## Verification

Built with `python build.py`, captured headless at 1440 px, 390 px and 320 px,
checked for overflow, keyboard tab order, and print output. Contrast computed
per token rather than eyeballed; the print sheet remaps every accent to black.
