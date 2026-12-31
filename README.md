# topic-to-keynote

A repeatable way to go from a talk topic to a clean Apple Keynote deck, with the science written down before anything is styled.

## Why Apple Classic White, not hand-made layouts

Classic White is a built-in Keynote master theme. Its typography, spacing, and contrast are already set, so your time goes into the talk rather than nudging boxes around. Its named layouts (Title, Title + Bullets, Section, Statement, Big Fact, Quote, Photo, Blank, and demo image layouts) map almost one-to-one onto the Markdown block types below, which makes turning a script into slides mechanical.

Each layout holds a fixed amount of text. When words do not fit, that is a signal to cut words, not shrink the font. Following that rule keeps every deck legible from the back of a room. The theme also stays neutral and clean, which suits a scientific audience, and figures drop into defined image regions instead of floating on the page.

## The four steps

**Step 1. Topic and questions**
Name the talk and write down the questions the opening slides must answer: who this is for, what the one claim is, and what would change their mind.

**Step 2. Research prep**
Collect the real sources, dataset accessions, and numbers you will cite. Write unknowns as `[待确认]` rather than guessing. Nothing gets invented.

**Step 3. Markdown script**
Write one block of Markdown per slide using the five block types: Title, Subtitle, Key Bullets, Footer / Boundary, and Speaker Notes. The science lives here and is reviewed here, before any styling.

**Step 4. Build in Keynote**
Map each slide's blocks onto a Classic White layout. If text overflows, go back to Step 3 and cut words; do not shrink the font. Size each figure to match its share of the slide's content.

## Four occasions this fits

**Person introduction.** Useful for introducing a visiting speaker or presenting a lab's focus in a few minutes without crowding slides with walls of text.

**Literature talk.** Works well for walking through a single paper or a body of work, keeping each claim tied directly to its figures and citations.

**Project proposal.** Fits short pitches for a research direction or grant outline where the audience needs to see the question, the evidence, and the next step quickly.

**Teaching.** Suits a lecture or seminar where clear pacing, readable diagrams, and prepared speaker notes matter more than custom slide design.

## Run a demo

Two worked demos sit under `demos/`, both built from open research directions in grapevine genomics:

- [`demos/31-str/deck.md`](demos/31-str/deck.md): genome-wide short tandem repeat (STR) variation, about 13 slides
- [`demos/17-inversions/deck.md`](demos/17-inversions/deck.md): large chromosomal inversions, about 14 slides

Each file is the Step 3 script. Read the Speaker Notes for the full argument, then lay each page into Classic White as described in [USAGE.md](USAGE.md). Rendered PDFs will be added next to each script.

## Use it as an agent skill

[`skill/SKILL.md`](skill/SKILL.md) is the same workflow written for an AI agent (Cursor, Claude, Gemini, or any assistant that reads skill files). It does not assume a particular model: at the start it asks who writes, who researches, and who draws.

## Repository layout

```
topic-to-keynote/
├── README.md                 this file
├── USAGE.md / USAGE.zh.md    how to use the workflow, English and Chinese
├── skill/SKILL.md            the agent skill
├── templates/                one-slide script template and Classic White master geometry
├── scripts/                  notes for the Markdown to Keynote build script
├── demos/                    worked examples (31-str, 17-inversions)
└── docs/DESIGN_NOTES.md      why these rules exist
```

## License

MIT. See [LICENSE](LICENSE).
