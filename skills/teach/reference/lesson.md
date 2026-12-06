# Lesson: the shape

Part of `teach`. Read at step 6, after `explaining.md`. The lesson is a
ladder: Beginner, Intermediate, Advanced. Aim for a 10 to 15 minute read.

```
Intro            the problem in the running example; the main lesson in 1 bold sentence
How to read      "New to it? Start at 1. Know the basics? Start at 5. Debugging? Start at 8."
Beginner         1 the world without it   2 what it does   3 naive questions   4 do you need it?
Intermediate     5 build it step by step (the derivation)   6 in this project
Advanced         7 to 8: what breaks, as symptom → cause → rule
Check yourself   application questions and the explain-back
Learn more       videos, blogs, sources, glossary
```

## Quick checks

End each Beginner and Intermediate section with 1 small multiple-choice
question about what that section explained. 3 options, 1 correct, 1 a common
beginner mistake. Each option has 1 to 2 sentences of feedback. Use only
words that the section explained.

## Beginner

1. **The world without it.** Tell what goes wrong in the running example
   without the concept. Count the problems: "This fails in 2 ways: ...".
2. **What it does.** In plain words, what it does about each problem.
   Name its jobs as a short numbered list with a bold lead on each.
3. **Naive questions.** 2 to 3 questions that a newcomer would not dare to ask,
   each answered in a short paragraph.
4. **Do you need it?** When to use it, and when not to.

## Intermediate

5. **Build it step by step.** The derivation from step 5 of `SKILL.md`,
   as `versions` tabs. For each step:
   - **Idea:** 1 sentence: what we try, in plain words.
   - The code: the idea only, 10 lines or fewer, pseudocode if clearer.
   - What happened: the real output of the run.
   - Why it broke, in the reader's terms, with "because".
   - The next idea, as a bridge.
   - A quick check.

   After the steps, 1 editable block that the reader can run, if the
   concept can run in JavaScript.
6. **In this project.** Follow 1 real path through the project with
   `file:line`. Say which step of section 5 each part matches.
   Explain the project's files in words; show at most 2 short code blocks.

## Advanced

7 to 8. **What breaks.** 2 or 3 failures that a user of this project can
meet. Title each one as the failure. For each: what the reader sees, why
it happens, and "**The rule:** ...". Put the trade-offs, the alternatives,
and the history here only if they help the reader decide something.
Keep each to 1 short table or timeline.

## Check yourself

- 3 questions about new situations in this project: "What would you do?",
  "X is broken. Where do you look?", "What happens if ...?".
- Each has 3 options, 1 a common mistake, with feedback.
- The explain-back: "Say it in your own words", with a model answer to reveal.

## Learn more

- The videos and blogs from `research.md`, new level first.
- The glossary: each term the lesson defined, in 1 plain sentence.
- The sources, with URL and the date checked.
- 1 line that points to the practice folder.
