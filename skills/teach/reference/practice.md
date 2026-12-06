# Practice folder: code the learner runs

Part of `teach`. Read at step 7.

## Layout

```
~/learn/<concept-slug>/
  README.md        the stages in order, how to run each check, the time for each
  lesson.json      the lesson content (see page.md); index.html is built from it
  check.<ext>      1 command: run the check of 1 stage, print PASS or FAIL and a hint
  derivation/      v0 to vN from step 5; each one runs and shows its failure
  lib/             helpers that the stages share, for example a parser loader
  01-worked/       the full code of 1 version, with subgoal labels and comments
  02-faded/        the same kind of code with blanks marked TODO
  03-parsons/      the shuffled lines and the trap lines, in a text file
  04-modify/       working code with 1 planted bug, and 1 feature to add
  05-make/         a stub: only the signature of the core function
  06-compare/      a script that runs the toy and the real tool on the same input
  fixtures/        the small input that all stages use
  solutions/       the answer to each stage; open it only after an attempt
```

Write only the folders for the stages of the level. Number them in order.
For example, the expert level has `01-modify/`, `02-make/`, and `03-compare/`.

## Rules

1. Use the main language of the project. If the concept belongs to a
   different language, use that language.
2. Keep the toy small: 200 lines or fewer for the full solution.
3. Use only the standard library and the packages that the project
   already has. Do not install a package. Do not use the network.
   Load a project package with `createRequire(<project>/package.json)`.
   Let the user set the project path with an environment variable.
4. In `06-compare/`, call the real tool from the project's installed copy.
   If the project does not have it, write the command to install it in
   `README.md`, and let the user decide.
5. Write nothing in the project folder.
6. Put the same fixture through each stage, so the learner sees 1 example
   change step by step.
7. Each TODO names the principle that it tests. Example:
   `// TODO (principle: each module runs once): return the cached exports`

## Checks

- The check runs the learner's code on the fixture and compares the output
  with the expected output.
- On FAIL, print the first difference and 1 hint. Do not print the answer.
- `03-parsons/`: the check compares the order of the lines in the
  learner's file with the correct order. It names the first wrong line.
- `04-modify/`: 1 check for the bug, 1 check for the feature.

## Verify before delivery

1. Run each check on the stub or the starting code. It must FAIL.
2. Copy each solution to a temporary folder, and run each check on it.
   It must PASS.
3. Run `06-compare/` and record its output in section 8 of the lesson.
4. If a check does not behave as in 1 and 2, fix the check or the code.
5. Run each fixture with the real runtime too (for example `node main.js`),
   so the lesson states where the toy differs from the real behaviour.
