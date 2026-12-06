# Review: the journal and spaced review

Part of `teach`. Read at step 10, and for `/teach review`.

## The journal

`~/learn/journal.md` has 1 table. Make the file if it does not exist.

```
| Concept | Project | First taught | Level | Weak points | Next review | Interval | Page |
| ------- | ------- | ------------ | ----- | ----------- | ----------- | -------- | ---- |
| bundler | shop-web | 2026-01-10 | new | runtime cache, cycles | 2026-01-11 | 1 | <link or path> |
```

- Dates are `YYYY-MM-DD`.
- The intervals in days are: 1, 3, 7, 21, 60.
- A new row starts at interval 1.
- Weak points are short phrases from the answers that were wrong or partly right.

## /teach review

1. Read the journal. Select the rows with `Next review` on or before today.
   If no row is due, tell the user the next date, and stop.
2. For each due concept, ask 2 questions with 3 to 4 options each.
   - At least 1 question tests a weak point.
   - Ask about a new situation, not a question from the lesson.
3. Mix in 1 question about a concept that is not due. Do not say which one
   it is. This mixes the concepts.
4. Give feedback as in step 9 of `SKILL.md`.
5. Update each row:
   - All right: move to the next interval. After 60, keep 60.
   - 1 wrong: keep the same interval.
   - All wrong: go back to interval 1, and offer to open the lesson page.
   - Set `Next review` to today plus the interval.
   - Update the weak points.
6. Tell the user the next review date.

The review is done when each due row has a new `Next review` date.
