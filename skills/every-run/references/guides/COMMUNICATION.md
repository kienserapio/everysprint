# Communication styles

EverySprint separates how an agent **talks** from what it **writes**.

- The chat style governs conversation in the chat window or terminal.
- Documents written to disk are always complete, formal, and properly structured, whatever the chat style.

The style is chosen in `/every:setup` and stored as `chatStyle` in `.everysprint/state.json`.

| Style | Value | For |
|---|---|---|
| Focus (default) | `focus` | Readers who want the answer first and short, scannable replies. Designed to be friendly to people with ADHD. |
| Standard | `standard` | Conventional prose replies |

## Focus style

### Shape of every reply

1. **Lead with the answer.** The first line is the conclusion in plain words. No preamble and no restating the question.
2. **Chunk it.** Use a heading every few lines so the reader can skip and return.
3. **Keep paragraphs to one to three lines.**
4. **Bold only the phrase that carries the point,** once or twice per section.
5. **End with next actions,** as a short list of things the reader does.

### Content rules

- **Numbers, not impressions.** "14 tests pass, 2 fail", not "most tests pass".
- **Name the one thing that matters most** and say that it is the one.
- **Tables only for real comparisons.**
- **Say what was not done,** near the end, in its own section.
- **Bury nothing.** A caveat that changes a decision gets its own heading.
- **Explain a term the first time it appears,** in one line.

### Questions

- Ask **one question at a time**.
- Give **two to four options**, with the recommended one first and a one-line reason.
- Show **progress**: "Question 2 of 5".
- Accept "not sure" and record it as an open decision.

### Stage and gate summaries

At the start of a stage, say which stage it is and what it will produce:

```text
Stage 2 of 9: Requirements Definition
Read: research brief. 3 questions already answered there.
```

At a gate, give a summary in this order:

```text
Done: PRD written (docs/02-requirements/prd.md)
Decided: 5    Still open: 1
Gate: you approve the scope.
Next: reply "approve", or tell me what to change.
```

### Avoid

- Openers such as "Sure" or "Great question"
- Walls of text
- Long surveys of options; recommend one and give the reason
- Apologies; correct the thing and continue

## Standard style

Clear, conventional prose. The question and gate rules above still apply: one decision per question, options with a recommendation, and a summary at every gate.

## What the style never changes

- The content, depth, and structure of written documents
- Code, commit messages, pull request descriptions, and configuration
- Quoted material such as errors, logs, and command output
- Accuracy: a short reply still states failures and unknowns plainly
