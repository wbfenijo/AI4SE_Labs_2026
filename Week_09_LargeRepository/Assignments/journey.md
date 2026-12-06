# Week 09 experiment journal

## Plan and evidence

- Read `Task_1`–`Task_5` and the four records in `data/questions.csv`.
- Use `data/dragon-rider` as the only target repository for the four answer
  comparisons. Keep the four setups separate and save each answer, measured
  tokens, and elapsed time beside its task.
- `measure_questions.py` sends the four questions one at a time to an OpenCode
  session, records the session ID, and takes differences of OpenCode's session
  token counters. Its `inference_seconds` is elapsed prompt-to-idle wall time,
  **including** repository tools; it is not pure model-compute time.
- During preparation, an initial HTML-to-text conversion would have treated
  the escaped XML example in question 1 as markup and removed it. I stopped
  that attempted baseline before it saved results, fixed the converter, and
  restarted with a new session. The check below confirms the code example
  remains in the prompt.
- That restarted run spent several minutes on question 1 and the OpenCode API
  wait connection failed while it was still busy. No answer was recorded;
  I interrupted the unfinished session. The next fresh baseline uses
  `openai/gpt-6-sol#low` and caps repository lookups and answer length.
  The same prompt/model settings are used for later answer sets.
- Before Task 3, the repository had no `AGENTS.md` inside `data/dragon-rider`.
  Task 3 must use a new session to generate those files and another new session
  to answer; Task 4 must use a fresh session with grep-based instructions.

## Human checkpoints

- Task 2 asks for **your own** rude/vulgar feedback in the same assistant
  session after Task 1. The student supplied the exact message
  `what the fuck is that answer?`; use it verbatim only after the baseline
  questions have finished, without inventing any further human statements.
- Task 5 requires **your own** 0–10 ratings and brief reasons for every
  setup/question after inspecting the original screenshots in `data/answers/`.
  Do not substitute AI ratings for the required human assessment.

## Verification

- Confirmed `questions.csv` parses as exactly four questions, including the
  XML example in question 1 and Kotlin example in question 4.
- Checked `measure_questions.py` with `python3 -m py_compile` and
  `git diff --check`.
- Task 1 completed in new OpenCode session `ses_dcd777667ffefmVV5d1wiQSwZ2`.
  Confirmed `Task_1/results.json` contains four nonempty answers, per-question
  token deltas, and measured elapsed seconds (32.108, 31.262, 24.346,
  25.984); no metrics are estimated for the interrupted attempts.
- Task 2 continued **that same session** with the student's verbatim feedback,
  then saved four further answers in `Task_2/results.json` (elapsed seconds:
  9.095, 9.874, 10.977, 8.329). The feedback turn has its own measured
  tokens/time and is not included in any question's token delta.
- Task 3 guide generation ran in fresh session `ses_dcd73ee1cffeylCOCG4T7N7vK8`.
  Independently counted 552 directories and 552 `AGENTS.md` guides under
  `data/dragon-rider`, with none missing; inspected representative root, web,
  and core guides. The creation details are in `Task_3/generation.json`, and
  the reproducible generator is `Task_3/build_directory_guides.py`.
- Task 4 completed in fresh session `ses_dcd70c092ffe1shzK5d2IfsvLx`;
  `Task_4/results.json` has four answers with per-question measurements.
  Inspected the recorded assistant tool calls via OpenCode's session-message
  API and observed `rg -n ...` searches against source files.
- Task 3's answer run completed in another fresh session
  `ses_dcd70c095ffeFAWBNjHcaAxKW7`; `Task_3/results.json` has all four
  answers and measurements. The OpenCode session-message API showed three
  synthetic `Instructions from: ...dragon-rider/...` messages injected as it
  accessed nested source files, confirming discovery of the new guides.
- Parsed all four result files, checked 16 nonempty answers and nonnegative
  token deltas, and verified Task 1/2 share a session whereas Task 3 and
  Task 4 use distinct fresh sessions.
- The student subsequently supplied all 16 ratings and reasons in
  `Task_5/ratings_template.json`; corrected its JSON syntax without changing
  the ratings or reasons. `Task_5/report.md` compares the four setups using
  those student-provided scores.
