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

# Week 05 Designing
- Awarded: 4.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: clean, structured conversation; what lead you to asking so specifically about 'independently deployed services'?; you chose interesting pattern of obtaining 1 architecture suggestion at a time; nice that you tried confronting achitectures 1 and 2 - it would be interesting to see each combination

## Task 2
- Awarded: 1b
- Commentary: I like that you kept asking for better ADR; the ADR has nice extra sections, Risks and everything later; but one important detail is missing - WHY was the selected architecture actually selected - there is comparison, there is explanation of the architecture and its consequences, but not why it is not verbalized why it was chosen; 

## Task 3
- Awarded: 2b
- Commentary: nice that the skill features quality checks; nice that your experience shows that skill enables faster (or least less human-in-the-loop actions) outputs; possible loss of depth can be mitigated by refining skill, or specializing an agent for simulating the questions about the decision in ADR; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI git commands

## Task 2
- Awarded: 1b
- Commentary: AST-based splitting is exactly what we hoped for; fallback to line-based splitting for long chunks is nice addition, and possible context-based information loss is nicely mitigated by the overlap

## Task 3
- Awarded: 1b
- Commentary: TF-IDF is an okay choice, but it would have been more interesting to see an embedder model used; same for the storage - vector database would have been more appreciated, even if the project is small

## Task 4
- Awarded: 0.5b
- Commentary: cosine is default for embeddings matching, but for a good reason - in most scenarios, it works the best

## Task 5
- Awarded: 1b
- Commentary: nice that the 'agent' with RAG worked (maybe it would have even without the RAG); nice catch about the test that does not pass; nice that you have tests for your solution

## Bonus 1
- Awarded: 1b
- Commentary: resolving dependencies deterministically (probably heuristically constrained by token budget too - main function would likely eventually expand to whole repository, right?) is a great idea, and some budget-constrained vector/BM25 addition is nice; repair loop concludes the flow nicely

# Week 08 Dissecting
- Awarded: 5b out of 5b
- Commentary: Rule in agents.md is an interesting concept for me, but seems like it's common for Open Code; my knowledge is that rules go to designated file(s), while agents.md contains non-obvious patterns and information of the repository -> but different harnesses come with different conventions

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 0b
