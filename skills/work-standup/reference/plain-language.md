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

Plain words must not make a claim stronger than the client word in "Status words".

- Say what each check proves, in what a customer or the business sees.
  Write "we deleted the data on purpose and the shop brought it back",
  not "the restore test passed".
- Say where the check ran: our machine, a test server, or the live server.
  If no record says, write "where: not known".
- Do not give a bare count. A number stands only next to what it covers.
- Put in Done only work that is finished and that a check proved.
  Work with a `redo` step, or changes not committed, goes in "In progress".
- Keep "fixed" apart from "fixed and checked again".
- Say who checked the work. Name a person only if a record names one.
  If the record says a subagent or an automated reviewer, write "an AI reviewer".
  Do not write "a second reviewer".
- Put work that nobody tried in "Not tested yet". It is not a known problem.
- If a risk has no owner in the records, write "nobody assigned".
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

For a check that is not in the table, say in 1 sentence what it proves, or leave it out.
Use "what they cover" only when a record says what it covers. If not, write
"our automatic checks pass" and nothing more.

## Template

Show at most 5 results in Done. Put the rest in "For the team" with `detail=on`.

```markdown
## Update: <window start> to <now> (<time zone>)

**Where we are:** <part n of m and what comes next, from the state file's list of pieces>

<1 sentence: the most important result of the period>

### Done
- <result and why it matters>: <what the check proved, where it ran, who checked it>

### In progress
- <what>: <how far it is, and what is still to check>

### Next
- <what we do next and what it gives>

### What we need from you
- <need>: <who gives it> - <what it unlocks>

### Not tested yet
- <what>: <when we test it>

### Risks to know
- <risk>: <its effect> - <what we do about it, or "nobody assigned">
```

- "Where we are": write it only if a state file lists the pieces by name.
  If it only gives a range such as "S0a..S13", write "part of a larger plan".
  If there is no plan, leave the line out. Do not count or name pieces from other files.
- Leave out an empty "In progress", "What we need from you", "Not tested yet",
  or "Risks to know" section. Write "none" in an empty Done or Next.
