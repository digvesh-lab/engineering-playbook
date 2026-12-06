# Page: build the lesson page from content

Part of `teach`. Read at step 8.

Do not write HTML. The page design, styles, and scripts are in
`assets/lesson-template.html`. For each lesson, write only
`~/learn/<concept-slug>/lesson.json`. The build script puts it into the template.
This keeps the cost of a lesson to its content.

## Build

```bash
node <skill>/scripts/build-lesson.mjs ~/learn/<slug>/lesson.json ~/learn/<slug>/index.html
```

The script checks the content. If it prints errors, fix `lesson.json` and run it again.

## lesson.json

Top level: `title` (2 to 4 words, no colon, for example "How bundlers work"),
`project`, `date`, `level`, `short` (section 1 in 1 to 2 sentences), `route`,
and `sections`.

- `route`: 1 item for each version of the derivation:
  `{ "label": "v0 join", "idea": "...", "result": "SyntaxError", "ok": false }`.
  It is the picture at the top of the page.
- `sections`: `{ "id", "title", "blocks": [...] }`, 1 for each lesson section.

Text fields accept `` `code` ``, `**bold**`, `[text](https://url)`, and
`{{term}}`. A `{{term}}` shows the glossary meaning on hover.

| Block `type` | Fields | Use for |
| ------------ | ------ | ------- |
| `p` | `text` | a paragraph |
| `list` | `items`, `ordered` | a list |
| `code` | `code`, `file`, `output`, `run` | code with its `file:line`; `run: true` adds Run and makes it editable (JavaScript only) |
| `note` | `text`, `kind: "warn"` | a note, or a warning such as "unverified" |
| `table` | `head`, `rows` | a table |
| `quick` | `q`, `options: [{ text, correct, why }]` | a quick check (3 options, 1 correct) |
| `quiz` | the same as `quick` | a section 2 or section 9 question |
| `reveal` | `label`, `text` | the explain-back prompt and its model answer |
| `versions` | `items: [{ label, file, code, output, failure, next, check }]` | the derivation tabs; `check` is a quick check |
| `flow` | `steps: [{ label, text }]`, `caption` | a pipeline with Step and Reset |
| `timeline` | `items: [{ when, text }]` | section 7 |
| `parsons` | `task`, `lines` (correct order), `traps` | a Parsons problem; the page shuffles the lines |
| `sources` | `items: [{ title, url, kind, checked }]` | section 10 sources |
| `links` | `items: [{ title, url, by, year, level, what }]` | section 10 videos and blogs |
| `glossary` | `items: [{ term, def }]` | section 10 glossary |

The template already gives: section links, a reading progress bar, Copy
buttons, light and dark themes, reduced motion, and a phone layout.

## Deliver

1. If the host has an artifact tool that publishes from files, publish
   `index.html` with the title of the lesson. If the tool cannot read
   `~/learn/`, copy the file to a folder that the session can read, and
   publish the copy. Give the user the link.
2. If the host has an artifact tool that takes content only, ask the user
   first: it sends the whole page through the model.
3. If there is no artifact tool, give the user the full path of `index.html`.

## Check before delivery

- The build prints no errors.
- If the host can run a headless browser, open the page 1 time. Confirm
  that each section shows, and that no block shows "Unknown block".
- Each `file:line` exists in the project. Each source has a URL and a date.

## Change the template

Change `assets/lesson-template.html` only to fix a bug or to add a block
type for all lessons. Add the new type to `BLOCKS` in `scripts/build-lesson.mjs`
and to the table above.
