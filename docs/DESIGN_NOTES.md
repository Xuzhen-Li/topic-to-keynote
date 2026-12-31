# Design Notes

This note records why `topic-to-keynote` is structured the way it is, based on real failures encountered while assembling long scientific Keynote decks.

## 1. Why Apple Classic White

When an AI agent or a script builds slides from scratch with absolute coordinates, the same defects appear repeatedly:
- Small body fonts (14 to 16 pt) paired with huge empty gaps.
- Inconsistent margins, misaligned headers, and decorative boxes that look synthetic.
- Temptation to shrink font size whenever a slide holds too many bullets.

Apple's built-in **Classic White** theme solves typography, hierarchy, line height, and contrast at the master level. By restricting Stage 4 to Classic White's 17 named masters on a 1920 x 1080 canvas with 96 px margins, every slide inherits a coherent visual baseline automatically.

## 2. Why custom image-frame exceptions exist

Keynote locks the aspect ratio of native photo placeholders on built-in masters. On `Title, Bullets & Photo`, the built-in photo slot sits at `(960, 100)` with dimensions `860 x 880` (nearly 1:1 square).

Scientific figures are often tall workflows (`3:4`) or wide genomic tracks and timelines (`3:1`). Forcing a `3:1` track into a `1:1` square either crops the data or shrinks it into illegibility.

Therefore, the skill allows controlled exceptions: on `Title & Bullets`, the layout builder may slightly narrow or shorten the native bullet box inside the 96 px margins and insert a newly created image frame in the freed region, using either `3:4` on the right or `3:1` across the bottom. A 16:9 infographic gets its own image frame below the native header, or on an explicitly selected `Blank` master. Native text stays inside the master text boxes at native font size, or moves into presenter notes.

## 3. Lessons from building a 110-slide research proposal deck

Several hard rules in `skill/SKILL.md` come directly from iterating on a real multi-part postdoc research proposal deck:

1. **Separate writing from layout completely.** Trying to edit scientific prose while debugging Keynote coordinates wastes time and introduces silent text drift. Making `deck.md` the single source of truth lets the writer (or web Gemini) polish the argument cleanly before layout begins.
2. **Treat overflow as a writing bug.** Every time a slide overflowed and was "fixed" by shrinking the font, readability suffered. Sending overflow back to Gate 2 forces tighter bullets and clearer claims.
3. **Keep scientific talks strictly about science.** Earlier drafts of research proposals sometimes drifted into target-journal lists or authorship-order speculation. Those lines add zero scientific value and distract reviewers. The skill excludes journal-target and authorship chatter by default, focusing instead on scientific questions, hypotheses, data resources, quantitative gates, and stop rules.
4. **Match image generation ratio to slot before generating.** Generating figures first and cropping them later ruins labels. Specifying the slot ratio (`1:1`, `3:4`, `3:1`, `2:1`, or `16:9`) in the `deck.md` slide index guarantees clean placement on the first pass.
5. **Do not stall on figure style samples.** Requiring a manual style-approval loop before batch figure generation slows down iteration without improving scientific clarity. Using the image model's default style with strict QA (legible text, real data, zero fabrication) produces usable schematics much faster.

## 4. Why schematics are generated directly by an image model

The first demo figures were square 1600 x 1600 flowcharts drawn with Pillow scripts: rows of boxes and arrows. They were rejected as not looking like figures from a paper. Drawing schematics with draw.io or scripts also tends to produce the same box layout.

The default is now direct image generation with web Gemini, in the white infographic style used for the earlier spleen deck: an English title at the top of the figure, several panels, small biology illustrations, and colours consistent across the deck. The skill stays model-agnostic; any image model that can follow the prompt template can be used. draw.io and script-drawn schematics are not used. Real paper figures are still used on slides that discuss a paper.

Because these figures are 16:9 and already contain a title, they cannot sit in the square right photo slot. Content slides use `Title Only`: the native title stays at the top and the figure fills the space below it inside the margins. The cover uses `Title & Bullets` so the title and subtitle stay at the top, with the figure below. Bullets are moved to presenter notes, so the spoken content is kept. The slide title is left at its native size, since enlarging it would repeat the title inside the figure. The native header limits the default figure to about two thirds of the canvas width. An optional explicit `Blank` master removes the repeated header and gives the titled figure more space. The existing default is preserved for decks that rely on the native header. Geometry is in `templates/classic_white_masters.md`.
