# DESIGN-CRITIC: The Weighing, design round r3

Reviewed from the r3 frames (design/scale-v5/r3/<page>/<profile>/NNN.jpg and contact.jpg for all six pages), plus my own Playwright probe of /scale/field-card (tap-target sizes, print PDF with print media, backgrounds on and off). Frame paths below are relative to design/scale-v5/r3/. Words are frozen; nothing here judges wording. Only the frames I opened are cited.

## 1. Scores (1 to 5)

| Axis | Score | One-line evidence |
|---|---|---|
| Concept fit ("quiet, exact, blunt, one moving part") | 4 | Dark ground, heavy Bricolage headlines, plain Public Sans body, hard-edged tool cards: it reads as an instrument (chapter/phone-dark/000, kit/phone-dark/003). The "one moving part" is not visible anywhere: the gradient never moves and appears once. |
| Hierarchy and focal point | 3 | H1 and short-answer box are strong (chapter/phone-dark/000). Sub-labels collapse into body copy ("The steps", "One step this week": late/phone-dark/003, 012). Gate flags low focal dominance (0.20 to 0.22) on every content page. |
| Typography | 4 | Two real families, tight heavy display against 18px body at a sane measure (gradient/desktop-dark/001). Minus: the NF seal sets "NF" in Georgia, a third visible face, and h3/label tier is missing. |
| Colour and contrast | 3 | Text contrast is fine. The ramp's first swatches sit at about 1.3:1 against the ground (gradient/phone-dark/002). One yellow does every job: links, kickers, rules, buttons, callout borders, checkboxes, the "abusive" end of the ramp, and "Find help". The cover rule is a green-to-red stoplight (cover/phone-dark/000), against the one-accent budget. |
| Spacing and rhythm | 3 | Good vertical air in prose. Cover is 29 to 56% empty per screen (report.json, cover empty[]) with a weak first viewport. The phone table is crushed to 100px columns (late/phone-dark/004). |
| Signature move (gradient) | 2 | Drawn properly once, horizontally on desktop (gradient/desktop-dark/001). On phone it stacks vertically while the sentence above it says "left to right" (gradient/phone-dark/002). Not reused on the DIAL card, the kit, or any chapter head (kit/phone-dark/003, chapter/phone-dark/000). The cover uses a different palette. |
| Phone usability | 3 | Dock with a 56px Leave is excellent (all frames). Header Search/Help labels overflow their 44px boxes (cover/phone-dark/000). NF seal sits on body text in every scrolled frame. "Safety note" badge measures 116x32 and "Full notice" 72x17 in the gate. |
| Motion and reduced motion | 3 | Reduced is designed (blanket transition/animation kill; reduced sheets match dark). But the NF seal runs a 7s infinite glow on the crisis page for no-preference users (library/scale/when-weighing-stops.html, `.nf-seal{animation:nf-sealidle 7s infinite}`), against "no effects on the crisis page". |
| Safety design | 3 | Leave in header, dock and sidebar. Find-help bar at top of the crisis page (crisis/phone-dark/000). Red conditions box is right (crisis/phone-dark/002). The badge is a detached chip. Find-help is not in the dock. The desktop find-help bar collides with the sticky contents. Discreet mode present. |
| Consistency across page types | 3 | Chrome, headings and dock are the same everywhere. The DIAL tool is a solid-yellow block in the chapter (gradient/phone-dark contact, frame 7) but an outline card in the kit (kit/phone-dark/003). The yellow-outlined callout means "safety" in one place and "emphasis" in another (chapter/phone-dark/001 vs late/phone-dark/008 sheet). |
| Print / kit | 3 | Kit does print on one page in two and three columns, a strong result (print PDF, one page). Faults: link text prints pale grey; with background graphics on, the page prints black margins and a black title band. |

## 2. MATERIAL fixes (ordered, things that hurt the reader)

1. **NF seal (every page; gradient/phone-dark/002, late/phone-dark/004, crisis/phone-dark/002, kit/phone-dark/003).** A fixed, glossy, red 46px circle sits over the right edge of the text and clips words ("notche", "jus", "yo"). It is the same red family as Leave and reads as a second alarm button next to it. On the crisis page it also pulses. Smallest fix: on /scale pages make the seal non-fixed (static, in the header row or at the page end with the footer nav), drop the red and the glow for a neutral outline, and remove `nf-sealidle` entirely on when-weighing-stops. Keep the House tab reachable, not floating.
2. **Header controls overflow (cover/phone-dark/000, kit/phone-dark/000, all phone frames).** "Search" and "Help" text is wider than the 44px bordered box and touches the wordmark, so the safety header looks broken. Smallest fix: `.bar a.b{min-width:44px;width:auto;padding:0 12px}`, tighten the wordmark, or move Search/Help into the dock "Contents" sheet at 390px and below. Leave must stay.
3. **Crisis page: find-help gets lost once you scroll (crisis/phone-dark/002, 010; crisis/desktop-dark/000).** The only persistent control is Leave. On desktop the full-bleed yellow bar (x 16 to 1424) overlaps and hides the last sidebar items ("Weighing stops, in practice", "The sentence to keep"). Smallest fix: on this page only, swap the dock's "Contents" for a yellow "Find help where you live", and set `.findhelp` to the content column width.
4. **Safety-note badge reads as a filter chip, and the yellow border does not mean "safety" (chapter/phone-dark/001).** The pill floats 40px above the box it labels, is under the 44px target (gate: 116x32), and the box uses the same yellow outline as ordinary callouts elsewhere. Smallest fix: attach the badge to the top-left of its box, use the danger red already on the crisis page for safety boxes only, force `min-height:44px`, and give "Full notice" a 44px row.
5. **Gradient ramp is hard to see and points the wrong way on phone (gradient/phone-dark/002).** The first swatches are opacity .18 of yellow on near-black, about 1.3:1, so the "rude" end nearly vanishes. The stack runs top to bottom under a sentence that says "left to right". Smallest fix: raise the opacity floor to about .45 and add a 1px outline per swatch; on phone draw the horizontal 7-segment bar first with the labelled legend beneath. This is the book's central picture.
6. **Sub-labels collapse into body (late/phone-dark/003 "The steps", 012 "One step this week"; gradient/phone-dark contact "Try it today").** The prompts that tell the reader what to do render at body weight. Smallest fix: one rule for block labels: 700 weight, 1.15rem, with a short accent rule above, so a tired reader can scan to "do this".
7. **Print link colour and background (print PDF of /scale/field-card).** In normal print the key safety-gate pointer "Go to When weighing stops" and "The full rules" print pale grey with a yellow underline. With background graphics enabled the sheet prints black margins and a black title band. Smallest fix in the kit print block: `a{color:#000!important}` and `html,body,.sky{background:#fff!important}`.
8. **Phone table is crushed (late/phone-dark/004).** Three columns at about 100px each wrap to 4 to 5 lines per cell and the NF seal sits on the header row. Smallest fix: below 480px render rows as stacked label/value cards (a CSS-only `display:block` with `data-label` prefixes).
9. **Cover first viewport has no way in (cover/phone-dark/000, 001).** The danger notice starts at the very bottom edge and "Start here" is one full scroll away, while the art block plus gaps eats about 56% of the screen. Smallest fix: cut the gap under the cover art and pull "Start here" into the first screen; keep the danger notice visible, not cut off.
10. **Cover rule is a green-to-red stoplight (cover/phone-dark/000).** It breaks the one-accent budget and gives the seven positions a good-to-bad traffic-light reading that the ramp avoids. Smallest fix: reuse the seven yellow steps.

## 3. Taste, not material

- Signature move used once. Reuse the seven-step strip as the header rule on every page and as a mini-scale on the DIAL card (R2 promised "reused wherever a case is placed").
- The cover painting (amber, red heart, masks) is a different register from "plain speech" (cover/desktop-dark/000). It is the one painted object, so fine, but the page below does not answer it.
- DIAL as a solid-yellow block (gradient contact sheet) against outline cards elsewhere; pick one tool-card form.
- Gate warnings of 5 font families are mostly fallbacks in stacks, but "NF" in Georgia is visible; 11 to 12 text colours (aim 6).
- Caps eyebrows ("MOVEMENT II...", "THE SHORT ANSWER", "A MADE-UP STORY") are kickers by the craft-floor standard; consider keeping only the safety-bearing ones.
- Kit on phone ends in about 6 screens of underlined "Ask yourself" links (kit/phone-dark contact); lighten with no underline and a muted style.
- Italic full-block stories (crisis/phone-dark/010) are heavy on a page where the reader is frightened; a lighter ground or upright type would calm it.
- Long gold hairline dividers repeat every section (late/phone-dark/003); they add little.

## 4. What must not change

- The dock with a 56px red Leave and the header Leave; the sidebar Leave on desktop.
- No effects on the crisis page beyond what is already calm (after removing the seal pulse), and the five conditions first, in the red-bordered box.
- The yellow "Find help where you live" action at the top of the crisis page (move or extend it, do not weaken it).
- Public Sans body at about 18px with the heavy Bricolage display; the short-answer box with its left bar.
- The desktop horizontal ramp (gradient/desktop-dark/001) as the model for phone.
- Reduced-motion handling, discreet mode, the one-page kit print layout, and the "Made-up story" labels.
