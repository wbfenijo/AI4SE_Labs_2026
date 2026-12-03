# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 4.75b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: I like your take on which frameworks you chose; your CoT prompt is not fully (or explicit CoT) but that's okay; if you are interested in LLM reasoning, look up think tags in prompting

## Task 2
- Awarded: 1b
- Commentary: okay report; visualization in Task 4

## Task 3
- Awarded: 1b
- Commentary: F1 is nice choice to balance between precision and recall; often used in classification/retrieval tasks

## Task 4
- Awarded: 1.75b
- Commentary: I'm missing visualisations here - violin plots are nice choice when applicable; consider also using parametric tests (if applicable)

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: when the task expected structured document, I did not expect it this much structured JSON, but of course it's allright; good that you restrict iteration count; good that you preserve blacklist across steps
- Breakdown:

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |
