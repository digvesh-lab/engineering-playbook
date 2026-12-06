# Explaining: how to write a lesson that people understand

Part of `teach`. Read before step 6. These rules have priority over the
other rules of the skill for all lesson text. The lesson is not an
instruction file: do not write it in the style of `SKILL.md`.

## The test

After each section, ask: could the reader now explain **what happens** to a
colleague, in their own words? If they could only name it, rewrite the section.

## The ladder

Every lesson goes Beginner → Intermediate → Advanced. Each rung uses only
what the rungs below it taught. Every reader gets the whole ladder. The
level from step 3 only says where to start reading.

| Rung | The reader | They leave knowing |
| ---- | ---------- | ------------------ |
| Beginner | has heard the word, cannot explain it | what it is, why it exists, whether they need it |
| Intermediate | knows what it is | how it works, step by step, and where it is in this project |
| Advanced | will run it or debug it | what breaks, why, and the rule that prevents it |

## Moves

1. **Start from the world without the thing.** Show the pain first. Title
   it as the problem ("Why 3 files load slowly"), not "What is X".
2. **Use 1 running example** with a name, and keep it to the end. Later
   rungs make it harder; they do not switch to a new example.
3. **Describe what happens, then name it.** "The bundler remembers which
   files already ran" first; then "this memory is called a **cache**".
   Define each term in bold, in the same sentence, the first time.
4. **Give the reason in the same sentence,** with "because" or "so".
5. **Say consequences in the reader's terms:** "the shop charges tax 2
   times", "the page is blank", not "state is corrupted".
6. **Answer the naive questions** as their own short sections: "Is it the
   same as a compiler?", "Does it run in the browser?", "Do I need one?".
7. **End a section with a bridge question** that the next section answers.
8. **1 analogy at most,** for the central idea, and say where it breaks.
   Stay literal everywhere else.
9. **Advanced sections start with what the reader sees** (an error, a slow
   page), then the cause, then the rule: "**The rule:** ...".
10. **End the beginner rung with "Do you need it?"** Be honest about when not to.

## Code and tables

- Code only where it proves the point. Keep each block to 10 lines or fewer.
  Show the idea, not the helpers: no file reading, no imports, no types.
  Pseudocode is fine when the real code adds noise.
- Use words, not backticks, unless the reader types the thing. "A file
  called `price.js`" is fine; "the `mapping` record" is not.
- A table follows a story. It never replaces one.
- Long code, build output, and reference tables go in the practice folder,
  not on the page.

## Voice

- Plain words. Short and long sentences mixed. Write "once" and "twice",
  not "1 time" and "2 times".
- No slogans, no fragments, no label templates such as "**Cause:**".
- Calm and factual. "I" for the author, "you" for advice.
- Hedge 1 claim at a time ("often", "usually"), never the whole lesson.

## Length

A lesson is short. Aim for a 10 to 15 minute read:

- Beginner: 3 to 4 short sections
- Intermediate: 2 to 3 sections
- Advanced: 2 to 3 failure sections
- then "Check yourself" and "Learn more"

If a section needs more, it is 2 lessons. Offer the second one at the end.
