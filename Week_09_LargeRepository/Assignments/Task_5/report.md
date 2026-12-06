# Task 5 — comparison of answer quality

The ratings in `ratings_template.json` are the student's assessments of the
answers in `../Task_1/results.json` through `../Task_4/results.json`, compared
with the reference screenshots in `../../data/answers/`. Scores are out of 10.

| Setup | Q1 | Q2 | Q3 | Q4 | Mean |
| --- | ---: | ---: | ---: | ---: | ---: |
| Basic | 6 | 9 | 9 | 9 | **8.25** |
| Rude feedback | 7 | 8 | 8 | 8 | 7.75 |
| Hierarchical guides | 6 | 8 | 9 | 9 | 8.00 |
| Guides + grep | 0 | 9 | 9 | 9 | 6.75 |

**Basic performed best by these ratings**, narrowly ahead of hierarchical
guides (8.25 versus 8.00). The student rated its explanations and proposed
changes for questions 2–4 highly; its answer to question 1 was less decisive
about which fix to use. Guides + grep received high scores for questions 2–4,
but the student's 0 for question 1, citing an insufficient explanation of how
to solve the problem, lowered its overall mean. These are subjective quality
ratings, not conclusions drawn from inference time or token use.
