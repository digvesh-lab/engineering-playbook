# Plain language: the client update

Part of `work-standup`. Read it when the audience is the default (client).

Write as a speaker who explains the work to a room of people who do not write code.
The reader must know in 10 seconds what is done, what is next, and what you need from them.

## Voice

- Start each item with the result and why it matters to the business or
  the user. Then say what the team did.
  Example: "If the server breaks, the shop data can now come back. We
  tested a full recovery."
- Use everyday words. Do not write a commit hash, a branch name, a step
  name, a file name, or a tool name. Say what the thing does.
  Example: "Litestream to R2" becomes "a live copy of the data in online storage".
- Explain a technical term the first time you use it, or remove it.
- Write short sentences in the active voice, with 1 idea in each. Say "we" for the team.
- Write each blocker as a need: what is needed, who gives it, and what it
  unlocks. Example: "We need a web address for the shop. When you choose
  one, we can turn on the secure padlock in the browser."
- Write a risk as a fact with its effect. Do not alarm and do not hide.
- Leave out internal detail: review rounds, process failures, records that
  disagree. Put them in "For the team" when `detail=on` is set.

## Honesty

Plain words must not make a claim stronger than the client word in "Status words" in the `work-standup` `SKILL.md`.

- Do not let 2 lines contradict each other. Something that runs only on
  a test setup is not live. Read the whole update once for this before you print it.
- Say who checked the work. Name a person only if a record names one.
  If the record says a subagent or an automated reviewer, write "an AI reviewer".
  Do not write "a second reviewer".
- Put in Done only work that is finished and that a check proved.
  Work with a `redo` step, or changes not committed, goes in Next.
- If a record line is too cryptic to translate with certainty, drop it.
  Do not guess what it means.

## Evidence level

Use the most detail that the evidence found supports.

| Evidence found | What the update can say |
| -------------- | ----------------------- |
| work-flow records with Test results | what each check proved, where it ran, what is not tested |
| PRs, CI, and reviews only | who approved, whether the automatic checks pass, where it was released |
| commits only | what was written, with the word "written, not yet checked" |

## Checks in plain words

| Check | Plain sentence |
| ----- | -------------- |
| automatic tests | "Our automatic checks confirm that <what they cover> still works." |
| CI on a PR | "The checks that run on each change pass." |
| a PR approved by a person | "<name> read and approved the change." |
| an AI review | "An AI reviewer read the code and found <result>." |
| a person tests by hand | "<name> tried <what> by hand and it worked." |
| a recovery or restore test | "We deleted the data on purpose and it came back." |
| a mutation check | "We broke it on purpose to confirm that our checks notice." |
| a security scan | "An automatic scan looked for known security holes and found <result>." |
| a speed or load test | "<what> stays fast with <how much load>." |
| lint, types, or build | leave it out for a client |

Use the table for wording only. A check is 1 short clause inside its item,
not an item of its own. For a check that is not in the table, say in a few
words what it proves, or leave it out. Use "what they cover" only when a
record says what it covers. If not, write "our checks pass" and nothing more.

## Template

Write 1 item for each deliverable, not 1 item for each check.

```markdown
## Update: <window start> to <now>

<1 sentence: the most important result of the period>

### Done
- <deliverable>. <what it does and why it matters>. <the check in 1 clause, and who checked it>.

### Next
- <what we do next and what it gives>. Unfinished work goes here, with what is still to do.

### What we need from you
- <need>. <who gives it>. <what it unlocks>.

### Risks to know
- <risk>. <its effect>. <what we do about it>.
```

- Add a line "Where we are: <part n of m>" after the heading only if a state
  file lists the pieces by name. If not, leave it out.
- Work that runs only on a test setup goes in 1 line in "Risks to know":
  what is not tried yet, and when we try it.
- Leave out an empty "What we need from you" or "Risks to know" section.
  Write "none" in an empty Done or Next.
