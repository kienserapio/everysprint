# Retrieval

Give the model the right passages from your own data at the moment it needs them, and measure whether the right passages were found.

## Purpose

Retrieval-augmented generation (RAG) finds relevant text in a knowledge source and places it in the prompt so the model can answer from it. It is the standard way to ground answers in data the model was not trained on.

Most poor RAG answers are retrieval failures, not generation failures. This file covers the full pipeline and puts evaluation of retrieval on its own footing. The result is the retrieval part of section 4 of `docs/ai/ai-spec.md` and an ADR for the storage choice.

## When it applies

| Stage | Use |
|---|---|
| [3 Architecture and Systems Engineering](../../stages/03-architecture-and-systems-engineering.md) | Decide whether to use retrieval, the store, the search method, and access control. |
| [6 Agentic Development](https://github.com/kienserapio/everysprint/blob/main/stages/06-agentic-development.md) | Build ingestion, search, and grounded generation. |
| [7 Independent Verification and Validation](https://github.com/kienserapio/everysprint/blob/main/stages/07-independent-verification-and-validation.md) | Run retrieval evals and access-control tests. |

## Decisions to make

1. Is retrieval needed, or does the source fit in the prompt?
2. What are the sources, who owns them, and how often do they change?
3. How is content split into chunks?
4. Which embedding model?
5. Which store?
6. Vector only, keyword only, or hybrid? Is there a reranker?
7. How are answers cited?
8. How is access control enforced at query time?
9. What retrieval metric and target count as passing?

## Step 1: Decide whether RAG is the right tool

| Situation | Use |
|---|---|
| The whole source fits comfortably in the context budget | Put it in the prompt, with prompt caching |
| Users search for exact names, codes, or IDs | Keyword search |
| Answers come from structured records | A database query, possibly via a tool |
| The source is large, text-heavy, and questions are open-ended | RAG |
| The model needs a style or skill, not facts | Examples or fine-tuning, not RAG |
| The data changes by the minute | A live tool call, not an index |

Anthropic's contextual retrieval article suggests that a knowledge base under about 200,000 tokens can simply be included whole in the prompt, with caching to keep it affordable (checked 2026-12-03). Start there when you can. It removes an entire system.

## Step 2: Ingest

Ingestion turns source material into clean, attributed text.

1. **Inventory sources.** For each: location, format, owner, update frequency, and who may see it.
2. **Extract text.** Handle each format properly. Preserve headings, lists, and tables. Check scanned documents for extraction quality.
3. **Clean.** Remove navigation, boilerplate, and repeated headers and footers.
4. **Screen.** Sources are untrusted input. Strip hidden text and flag content that looks like instructions to a model. See [09-guardrails.md](09-guardrails.md).
5. **Attach metadata.** Source ID, title, section path, URL or location, last-modified date, access scope, and content hash.
6. **Make it repeatable.** Ingestion is a job that can be rerun, not a one-off script. The content hash lets it skip unchanged documents.

## Step 3: Chunk

A chunk is the unit that gets indexed and retrieved. Chunking decides what a "hit" can contain.

| Strategy | How it splits | Fits | Weakness |
|---|---|---|---|
| Fixed size with overlap | Every N tokens, overlapping by a small share | Unstructured text, quick baseline | Cuts across sentences and ideas |
| Structure-aware | At headings, paragraphs, list items, or code blocks | Documentation, articles, policies | Sections vary widely in size |
| Recursive | Try large boundaries first, then smaller ones until under the size limit | Mixed content | More code than fixed size |
| Semantic | Where the topic shifts, detected by embedding similarity | Long prose without headings | Slower and costlier ingestion |
| Document as chunk | One short document per chunk | FAQs, tickets, product records | Fails on long documents |
| Parent and child | Index small chunks, return the larger parent section | Precise matching with fuller context | More storage and plumbing |

Guidance:

- Start with structure-aware splitting where the source has structure, and fixed size with overlap where it does not.
- Keep tables, code blocks, and list items whole.
- Store the section path with each chunk.
- There is no universal best chunk size. Anthropic notes that size, boundaries, and overlap all affect results. Choose by retrieval eval on your own data, and change one variable at a time.

### Contextual chunk enrichment

A chunk cut from a document often loses what it is about. "Revenue grew 3% over the previous quarter" does not say which company or quarter.

Anthropic's contextual retrieval method fixes this at ingestion time:

1. For each chunk, give a model the whole document and the chunk.
2. Ask for a short statement that situates the chunk within the document.
3. Prepend that statement to the chunk.
4. Embed the enriched text and also index it for keyword search.

Anthropic reported that this reduced top-20 retrieval failures on its test sets, with further gains from adding keyword search and a reranker (checked 2026-12-03). The figures are from their data, so measure on yours.

Cost control: the whole document is resent for every chunk, so cache the document prefix and use a small model. Batch processing suits this job.

## Step 4: Embed

An embedding model turns text into a vector so that similar meanings land close together.

- Choose by retrieval eval on your data, then by price, vector size, and language coverage.
- Use the same model, version, and settings for documents and queries.
- Record the model identifier and dimension count with the index.
- Changing the embedding model means re-embedding everything. Plan for a parallel index and a switch.
- Some models take a different instruction or prefix for queries than for documents. Follow the model's documentation.
- Embeddings are derived from the source text and can reveal it. Protect them like the source.

## Step 5: Choose a store

Default rule: **if the project already runs Postgres, start with pgvector.**

| Option | Choose when | Trade-off |
|---|---|---|
| pgvector in existing Postgres | Already on Postgres; vectors should live beside relational data | One system, joins and SQL filters, transactional updates, existing backups and access rules. Tuning is your job at large scale |
| Dedicated vector database | Very large indexes, heavy filtering at scale, or built-in hybrid and multi-stage search are needed | Purpose-built features. A second system to run, secure, and keep in sync |
| Search engine with vector support | Already running one for keyword search | Mature keyword ranking. Another system if not already present |
| In-memory or file-based index | Prototypes, tests, small static sets | No operations. Does not scale and has no access control |

pgvector facts worth knowing, from its README (checked 2026-12-03):

- With no index, search is exact and has perfect recall. That is fine for small tables and is the right baseline for evals.
- Two approximate index types exist. HNSW gives a better speed and recall trade-off and can be built on an empty table, at the cost of slower builds and more memory. IVFFlat builds faster and uses less memory but needs data present first and careful tuning.
- Adding an approximate index can change results. Rerun retrieval evals after adding or tuning one.
- With approximate indexes, a `WHERE` filter is applied after the index scan, so a selective filter can return too few rows. The README describes remedies, including iterative scans, partial indexes, and partitioning.
- Indexed vector types have dimension limits. Check them against your embedding model.

Move to a dedicated store only on evidence: a measured latency, recall, or scale problem that tuning did not fix. Record the move as an ADR.

## Step 6: Search

### Hybrid search

Vector search matches meaning. Keyword search matches exact terms such as product codes, error strings, and names, which embeddings often miss. Running both and merging the results is called hybrid search.

1. Run a vector query and a keyword query for the same input.
2. Take a candidate list from each.
3. Merge by rank. Reciprocal rank fusion is the common default, since it needs no score calibration between the two lists.
4. Pass the merged list on to reranking or directly to the prompt.

In Postgres, the keyword side is the built-in full-text search. The pgvector README describes combining the two and merging with reciprocal rank fusion or a cross-encoder. Dedicated stores usually offer fusion as a query feature.

### Reranking

A reranker scores each candidate against the query directly and reorders them. It is slower per item than vector search but more accurate, so it is applied to a short candidate list.

1. Retrieve a wide candidate set, wider than you will use.
2. Rerank against the query.
3. Keep the top few for the prompt.

Reranking adds latency and cost per query. Add it when retrieval evals show the right chunk is in the candidates but ranked too low.

### How many chunks to pass

More chunks raise the chance the answer is present and also raise cost and distraction. Anthropic found 20 chunks beat 10 and 5 in its tests and advises testing for your own case. Choose the number by evals.

### Query handling

- Rewrite follow-up questions into standalone queries before searching. "What about the second one?" retrieves nothing useful.
- Apply metadata filters (tenant, date, document type) in the query, not afterwards.
- Decide what happens when nothing relevant is found. The model should say so, not answer from memory.

## Step 7: Ground and cite

1. Place retrieved chunks in a delimited block, each with its source ID and title.
2. Instruct the model to answer only from the provided material and to say when the material does not contain the answer.
3. Require a citation for each claim, pointing to a source ID.
4. Verify citations in code: every cited ID must be one that was actually supplied.
5. Show sources to the user as links, so they can check.

For long material, asking the model to extract supporting quotes first and then answer improves focus. Some providers offer a native citations feature that returns the exact supporting passage and its location, which is more reliable than asking for quotes in the prompt. Check that it is compatible with the other features in use. Anthropic documents that its citations feature cannot be combined with schema-constrained JSON output (checked 2026-12-03).

## Step 8: Keep it fresh

- Re-ingest on a schedule or on a change event from the source.
- Update by content hash, so unchanged chunks are not re-embedded.
- **Propagate deletions.** A document removed from the source must leave the index. Test this.
- Store last-modified dates and show them where staleness matters.
- Monitor index age and alert when ingestion stops.

## Step 9: Enforce access control

Retrieval must never return text the current user is not allowed to see. OWASP lists cross-tenant leakage through shared vector stores among the risks in its vector and embedding entry.

1. Store an access scope with every chunk: tenant, owner, group, or role.
2. Apply the scope as a filter inside the search query, using the authenticated user's identity from the server session.
3. Never rely on the prompt to withhold content. If it reached the context, treat it as disclosed.
4. In Postgres, use the same row-level rules as the source tables where possible.
5. Test it: an eval case where user A asks about user B's document must return nothing from it.
6. Log which chunks were retrieved for which user.

## Step 10: Evaluate retrieval separately

Build a retrieval eval set: real questions, each labeled with the chunks or documents that contain the answer. Thirty to fifty is enough to start.

| Metric | Question it answers | Definition |
|---|---|---|
| Recall at k | Did we find what was needed? | Share of the labeled relevant items that appear in the top k results |
| Precision at k | How much of what we returned was useful? | Share of the top k results that are relevant |
| Hit rate at k | Did at least one useful item appear? | Share of queries with any relevant item in the top k |
| Mean reciprocal rank | How high was the first useful item? | Average of 1 divided by the rank of the first relevant result |

Procedure:

1. Set k to the number of chunks you pass to the model.
2. Establish a baseline with exact search and no reranker.
3. Change one thing at a time: chunking, embedding model, hybrid, reranker, index settings.
4. Favor recall at the candidate stage and precision after reranking.
5. Then evaluate the final answers for correctness and groundedness. See [08-evals.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/08-evals.md).
6. When an answer is wrong, check retrieval first. If the needed chunk was not retrieved, no prompt change will fix it.

Record the target, for example "recall at 20 of at least 0.9 on the retrieval set", in the spec's Evals section.

## Checklist

- [ ] The "fits in the prompt" option was considered first.
- [ ] Sources are inventoried with owner, update frequency, and access scope.
- [ ] Ingestion is a repeatable job that handles updates and deletions.
- [ ] Chunking strategy was chosen by retrieval eval.
- [ ] The embedding model and dimensions are recorded with the index.
- [ ] The store choice has an ADR. pgvector was the default if on Postgres.
- [ ] Hybrid search and reranking were added only where evals showed a gain.
- [ ] Answers cite sources, and citations are verified in code.
- [ ] Access scope is filtered inside the query, and a cross-user test passes.
- [ ] A retrieval eval set exists with a recall target.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| RAG built for a small source | Total source size is under the context budget | Put the source in the prompt and cache it |
| Chunks lack context | Retrieved chunks are on topic but ambiguous about what they refer to | Add contextual enrichment or parent retrieval |
| Exact terms missed | Queries with codes or names fail while paraphrases work | Add keyword search and fuse |
| Right chunk ranked low | Recall at 100 is high, recall at 10 is low | Add a reranker |
| Filter starves results | Filtered queries return fewer than k rows | Use the store's filtered-search options, partial indexes, or partitions |
| Stale answers | The answer cites a deleted or outdated document | Fix deletion propagation and the re-ingest schedule |
| Cross-user leakage | The cross-user eval returns another user's text | Move the scope filter into the query and add row-level rules |
| Invented citations | A cited ID was not in the supplied chunks | Verify IDs in code and reject or retry |
| Prompt tuned to fix a retrieval miss | The needed chunk is absent from the retrieved set | Fix retrieval, then re-evaluate |
| Results change after indexing | Evals drop after adding an approximate index | Tune index settings against the exact-search baseline |

## Sources

All checked 2026-12-03.

- Anthropic, "Introducing Contextual Retrieval" (chunk enrichment, hybrid with BM25, reranking, small knowledge bases, chunk count): <https://www.anthropic.com/news/contextual-retrieval>
- pgvector README (exact and approximate search, HNSW and IVFFlat, filtering, hybrid search, dimension limits): <https://github.com/pgvector/pgvector>
- Qdrant, "Hybrid queries" (fusion methods and multi-stage queries in a dedicated store): <https://qdrant.tech/documentation/concepts/hybrid-queries/>
- Anthropic, "Citations" (native citation feature): <https://platform.claude.com/docs/en/build-with-claude/citations>
- Anthropic, "Prompting best practices" (document placement, quotes first): <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices>
- OWASP, "LLM08:2025 Vector and Embedding Weaknesses": <https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/>

Chunking strategies and the retrieval metrics above are standard information-retrieval practice. No single primary source is cited for them.
