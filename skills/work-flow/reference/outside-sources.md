# Outside sources: detail

Part of the `work-flow` contract. The rules in `SKILL.md` have priority.

Read it when `work-assess` lists the sources of a task, `work-grill` runs
the outside check, `work-propose` designs the guards, or `work-retro` tags
an escaped bug.

## Words

- **Outside source**: an input, a rule, a system, a person, or a clock that
  this repository does not control.
- **Escaped bug**: a bug that a run released because it did not know a
  fact about an outside source.
- **Guard**: code that makes a wrong assumption visible after release. A
  guard counts, quarantines, alerts, or refuses. It never drops data silently.
- **Domain owner**: the person who knows the outside source. The user can
  be the domain owner, or can forward the questions to that person.

## The source list (in `work-assess`)

For each input, rule, and dependency that the change touches, ask: "Does
this repository control it?" Record each source that it does not control:

```
outside: <n>   depth: none | light | full   (score <n>: <n> sources x <1|2> + <escaped>)
- <source name> | <kinds> | <what the change does with it> | evidence in reach: <samples, docs, memory, none>
```

Rules:

- Count a source only if the change alters how the code handles it. A
  refactor that keeps the behaviour counts 0.
- A source can have more than 1 kind. A filings feed is often data, rules,
  time, and identity.
- Do not count the code, the tests, or the config of this repository. Count
  a config value that an outside rule sets, such as a tax rate.
- If you are not sure whether the repository controls a source, count it.

## The depth score

`score = outside sources x (1 if risk is low, 2 if risk is high) + 2 for each source with an escaped bug in memory`

| Score | Depth | What `work-grill` does |
| ----- | ----- | ---------------------- |
| 0 | `none` | records "no outside source"; asks nothing more |
| 1 to 3 | `light` | asks the core questions (marked `*`) of each kind that applies |
| 4 or more | `full` | asks the core questions; measures outside data on real samples; asks a question without a mark only if the task, a sample, or an escaped bug points to its case |

No switch sets the depth. The user can ask for a different depth. Record the user's choice and the score.

## The questions

Ask only the questions of the kinds that the source has. If 2 sources
share a kind and an answer, ask the question 1 time.

Skip a question without a mark (`*`) that cannot change the design, and
record nothing for it. Do not skip a core question (`*`). Each core
question ends in a fact, an assumption with a guard, or `n/a: <reason>`.
No sample and no document is not a reason for `n/a`. Then write an
assumption.

Record the core answers in 1 line for each kind. Point to a fact or an
assumption by its id, and do not repeat its text:

```
core: <kind>: 1 F2 | 2 A1 | 3 n/a: <reason>
```

**Outside data** (feeds, filings, uploads, scraped pages, partner files)

- `*` What do real samples show? Read real records, not fixtures that this repository wrote.
- `*` Which records repeat, correct, amend, withdraw, or supplement an earlier record? How does a record show the link?
- `*` Which fields are missing, empty, malformed, in a different format, or in a different encoding?
- What is the volume, the frequency, and the order? Do records arrive late or out of order?
- Did the format change over time? Do old records have a different shape?
- Can the source delete or replace a record after we read it?
- Which free-text fields carry a language, a script, or a unit?

**Outside rules** (law, standards, contracts, client policy, industry habit)

- `*` What is the source of the rule, and who owns it? Get the document or the person.
- `*` When did the rule change? Do old records follow the old rule?
- `*` Which exceptions exist, and who grants an exception?
- Does the rule differ by region, client, entity type, or size?
- Is the rule written down, or is it a habit of the people who do the work?
- How do we learn of the next change?

**Outside systems** (APIs, vendors, services of other teams, SDKs)

- `*` What occurs on a timeout, a rate limit, a partial failure, or an error that looks like a success?
- `*` Is a call safe to repeat? What does a retry do to the other side?
- `*` Which version and endpoint do we call? When does that version end, and how does the vendor tell us? Pin the version in the code.
- How does the system page, sort, and filter? Is the data eventually consistent?
- How does the sandbox differ from production?
- What does each call cost, and what is the quota?
- When does a credential expire, and what occurs then?

**People and processes** (reviewers, approvers, operators, end users)

- `*` What do people do before and after this step, outside the system (spreadsheets, email, manual fixes)?
- `*` What do they do that the code assumes they do not: 2 at once, undo, bulk actions, stop and resume, the back button?
- `*` Which manual step can be late, skipped, or reversed? What occurs then?
- How many items does 1 person do in 1 day? On which device?
- Which permissions do people have in practice, and which on paper?
- Which mistakes are common? Which misuse is possible?

**Time** (time zones, fiscal years, holidays, cut-offs, effective dates)

- `*` Which time zone does each timestamp use? Which time zone does the user mean?
- `*` Which calendar applies: the fiscal year, the start of the week, business days, holidays?
- `*` Which date decides: the event, the filing, or the processing date?
- `*` A report for a past period is already out. Then a late record for that period arrives. Do we change the old numbers, or count the record in the current period? Who must know?
- What occurs at a daylight-saving change, at the end of a month, and on 29 February?
- Which rules or prices change on a date? Can a record be backdated?

**Identity** (names, companies, codes, currencies, languages)

- `*` Can the same real event reach us from more than 1 source (a second exchange, feed, or partner)? What links the copies?
- `*` How can 1 real thing show as 2 records (a re-send, a new id), or 2 real things as 1 record?
- `*` Which spellings and forms occur: initials, titles, case, accents, transliteration, abbreviations, old names?
- `*` Which identifier is stable? Who issues it? Can it change or be used again?
- Which units and currencies occur? Who converts them, and at which rate and date?
- How is a wrong merge undone?

## How to answer

Answer each question from the first source that can answer it:

1. a real sample: measure it, and give the count of records that hit the case
2. a primary document: call `work-research`, and use only `evidence` findings
3. a fact in `sources.md` of project memory, checked against the code
4. the user
5. the domain owner, through a question that the user forwards

Find facts yourself. Ask the user only what the sources 1 to 3 cannot answer.

If no source answers, write an assumption. Do not choose a silent default.

```
A<n>: <what we assume> | <kind> | guard: <the guard> | wrong if: <the signal after release>
```

## Guards

Each assumption gets 1 guard or more. The guard must make a wrong
assumption visible. Use the guard of the kind:

| Kind | Guard |
| ---- | ----- |
| Outside data | validate at the boundary; put a record that breaks the assumption in a quarantine queue with a count; never drop it |
| Outside rules | keep the rule values in config with an effective date and a source link; test the examples of the rule document |
| Outside systems | a timeout and a bounded retry with an idempotency key; the version pinned in 1 constant; a contract test on a recorded response; an alert on an unknown status, field, or deprecation header |
| People and processes | a version check for 2 editors at once; undo or a confirmation; an audit log; a usage count after release |
| Time | store UTC and the source time zone; keep calendar values in config; test each boundary date; a rule and a test for a late record in a closed period |
| Identity | keep the raw value; match with a score; send an unsure match to review; never merge below the threshold |

If no guard can make a wrong guess visible, and the risk is high, ask the
user before `work-propose`. The user can answer, ask the domain owner, or accept the risk.

## What to record

Record only what changes the design. Do not record each question and its answer.

- the source list from `work-assess`
- the `core:` lines
- each fact that a sample, a document, or the user gave, in 1 line with its count or source
- each assumption `A<n>` with its guard
- the questions for the domain owner

Keep it short:

- Write each fact and each assumption in 1 line of 30 words or fewer.
- If 2 assumptions share 1 guard, write 1 assumption.
- Write these items 1 time, in the state file. Do not copy them to a notes file.

## Questions for the domain owner

Write the questions that only the domain owner can answer as a numbered
list, in plain words, with no code names. Ask only about a high-risk
assumption, with 5 questions or fewer. Give each your recommended answer
and the assumption that the build uses until the answer arrives. The user
can forward the list. The build does not wait for the answers, except for
the case in "Guards" above.

## Escaped bugs (in `work-assess` and `work-retro`)

For a bug, record in the state file: `escaped: <kind> | n/a`. If the bug
came from an outside source, also record whether an earlier run listed
that source. Find the run in `index.md` of project memory. `work-retro`
groups these lines.
