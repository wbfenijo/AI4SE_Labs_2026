# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The network is a well-structured LangGraph state graph with three distinct LLM-invoking nodes (extract, synthesize, revise), a deterministic finalize node, and a review/revise feedback loop bounded by an iteration cap. Three different configurable models are wired through structured output. The output is a single JSON document with unique IDs, source-document tracing, priority scale, name/explanation pairs, a blacklist, and explicit prompts driving dedup, consistency, completeness, and conflict handling. All ANS and OS requirements are met, earning the full 4.97b (reported as 5b).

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

### Evidence for each met requirement

**ANS1** — `requirements_network.py:104-123` (`extract`), `:125-156` (`synthesize`), `:175-202` (`revise`) — three distinct graph nodes that invoke `ChatOpenAI` via `.invoke(...)`, satisfying the requirement for at least three agentic (LLM-invoking) nodes.

**ANS2** — `requirements_network.py:204-231` (`finalize`) — a pure deterministic node that assigns `REQ-###` IDs, validates cited source filenames against the loaded corpus, builds the final output dict, and raises on unsupported sources; no LLM call.

**ANS3** — `requirements_network.py:158-173` (`review`) and `:233-236` (`route_after_review`) with conditional edge `review → {revise | finalize}` at `:247` and edge `revise → review` at `:248` — the review node audits synthesized requirements and routes back to revise, forming a feedback loop bounded by `iteration >= 2` in `route_after_review`.

**ANS4** — `requirements_network.py:264-266` (`--extractor-model` `gpt-5.4-nano`, `--synthesizer-model` `gpt-5.6-luna`, `--reviewer-model` `gpt-4o-mini`) passed to `make_model`/`:93` — three distinct LLM model names wired into the graph.

**ANS5** — `requirements_network.py:22` (`from langgraph.graph import END, START, StateGraph`), `:238-250` (`graph = StateGraph(...)` with `add_node`/`add_edge`/`add_conditional_edges`/`compile`) — implemented in LangGraph.

**OS1** — `requirements_network.py:220-231` (`finalize` returns a single `output` dict written to one file at `:257`) — the output is a single structured JSON document (`output/requirements.json`).

**OS2** — `requirements_network.py:208-211` (`"id": f"REQ-{index:03d}"` for each enumerated requirement) — every requirement receives a unique `REQ-###` identifier.

**OS3** — `requirements_network.py:126-128` (synthesize prompt: "Remove semantic duplicates") and `:159-161` (review prompt: "Reject if requirements are duplicated") plus `Review.issues`/`:47` — the network explicitly deduplicates; the resulting 44 requirements are distinct.

**OS4** — `requirements_network.py:31` (`source_documents: list[str] = Field(min_length=1)`) carried through `Candidate`, populated from loaded document sources at `:66-73`, and the review prompt at `:163-168` validates each source against the exact filename catalog — every requirement cites its deriving input documents.

**OS5** — `requirements_network.py:27-30` (`Candidate.name`, `Candidate.explanation`) and the extract prompt at `:109` ("Return concise names and paragraph-length explanations") — each requirement has a short name and a paragraph-long explanation.

**OS6** — `requirements_network.py:30` (`priority: Literal["Must","Should","Could"]`) and `:222-226` (`priority_scale` dict explaining each level) — every requirement has an assigned priority and the document defines the priority scale.

**OS7** — `requirements_network.py:126-128` (synthesize prompt: "resolve terminology") and `:159-161` (review prompt: "Reject if ... contradictory") — terminology is standardized and contradictions are rejected before finalization.

**OS8** — `requirements_network.py:105-109` (extract prompt: "Extract every distinct, testable software requirement") and `Review.missing_topics`/`:49` with revise using audit feedback at `:175-184` — completeness is driven by the extractor and the reviewer's `missing_topics`.

**OS9** — `requirements_network.py:34-42` (`DiscardedRequirement`, `CandidateBatch.discarded_requirements`), threaded through `synthesize`/`:149-155`, `revise`/`:194-200`, and emitted as `discarded_requirements` in the final output at `:228` — discarded/conflicting/nonsensical requirements are recorded with a reason and source documents.
