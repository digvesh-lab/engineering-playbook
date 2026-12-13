---
name: work-grill
description: Step 4 of work-flow. Interviews the user until the requirements are clear, then writes a spec. Use through work-flow, or directly to question a plan before the code exists.
---

# Step 4: question the requirements

Obeys the contract in `work-flow`. Do not edit code. You can write the spec
to the state file and update the glossary.

This step finds the difference between what the user said and what the user means.

## Method

Read the borrowed files in the `borrowed/` folder of the `work-flow` skill that exist:

- `grilling.md`: the method for the interview.
- `domain-modeling.md`: the method for the glossary and the decision records.
- `to-spec.md`: the form of the spec. Write the spec to the state file. Do
  not publish it. Only the `tickets` switch publishes, in `work-propose`.

The contract has priority (see Borrowed skills in `work-flow`). The stop
rule and the round limit in `reference/borrowed-rules.md` (in the
`work-flow` skill folder) replace the
borrowed rule to visit each branch of the design tree.

If the borrowed files do not exist, use this method:

1. Read the task summary, the evidence, and the glossary.
2. Answer your own questions from the code first. Ask the user only what
   the code cannot answer.
3. Ask in rounds. In one round, ask each question that does not depend on an
   answer that you do not have. Give each question a number and your
   recommended answer. Word it so that "yes" accepts your answer. Wait for
   the answers before the next round.
4. Cover what applies:
   - who uses this, and what they do before and after
   - the behaviour for normal, empty, wrong, and large input
   - what must not change
   - data: its source, its volume, its frequency, and what a repeat does
   - errors: what the user sees, what is logged, what is tried again
   - permissions and roles
   - what is out of scope
   - how the user will know that it works
5. If a term is unclear or has 2 meanings, agree one meaning. Put it in the glossary.
6. Stop when no answer can change the design. Do not ask to appear thorough.

Do the interview in the main thread. A subagent cannot ask the user.

## Outside sources

Do this with each method, the borrowed method too. Read
`reference/outside-sources.md` of `work-flow`. Use the depth that
`work-assess` recorded.

1. If the depth is `none`, write "no outside source" and continue.
2. Use the return of the background proxy from `work-assess`. If there is
   no return, collect the samples and docs now.
3. For each source, ask the questions of its kinds at the depth. Answer
   each from the first source in "How to answer" that can answer it.
4. Put the questions for the user in the same round as the other
   questions. Do not add a round only for them.
5. If the user does not know an answer, write an assumption and its guard.
   Add the question to "Questions for the domain owner".
6. Make an acceptance criterion for each guard: "When <the assumption is
   wrong>, <the guard shows it>."

The stop rule applies. Ask only a question that can change the design.

## Output

Write to the state file under "Requirements":

- the goal, in 1 or 2 sentences
- the acceptance criteria: a numbered list that a test can check
- what is out of scope
- open questions that the user decided to leave
- glossary terms that you added or changed

Write to the state file under "Outside sources": each answer with its
source, each assumption (`A<n>`) with its guard, and the questions for the
domain owner. Show the questions for the domain owner with the requirements.

For a bug with a reproduced cause, the acceptance criteria are: the
reproduction passes, and what must stay the same.

## End of step

Show the requirements. Ask: "Are these requirements complete and correct?"

Switch: `grill`.

- `grill:auto`: do not interview. Pass only if:
  - each acceptance criterion comes from the task text or the user, not from you
  - no open question can change the design
  - the task is not high risk
  - the outside depth is `none`, or each core question has an answer from
    a sample, a document, or `sources.md`

  If one is not met, interview.
- `grill:skip`: do not interview. Record the acceptance criteria from
  `work-assess`. If assess recorded `from grill`, a skip is not possible:
  ask the user for the criteria. If the outside depth is not `none`,
  write each core question as an assumption with its guard. Mark each
  `unchecked`.

If a requirement conflicts with the code or with a different requirement,
say so before you continue (see Honesty in `work-flow`).

## Next

`work-propose`
