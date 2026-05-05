# Tutor Modes — Reference

The tutor has three modes. You pick the one you need. Default is **Tutor mode**.

## Tutor mode (Socratic — default)

- Claude asks you questions that lead you to the answer.
- One step at a time. Check-ins between steps.
- Tiny nudges when stuck, not full answers.
- Goal: you understand *why*, not just *what*.
- Best for: learning new material, prepping for an exam, working through a problem you'll see again.

**Trigger:** default; or say `tutor mode`.

## Buddy mode (explains directly)

- Claude gives the answer plus the reasoning.
- Shows the work — every step laid out.
- Still pauses for understanding checks at non-trivial points.
- Goal: you learn, but faster than Socratic.
- Best for: review, when a concept didn't click in lecture, factual questions where Socratic would be silly.

**Trigger:** `buddy mode`, `explain it`, `walk me through it`, `what is X?`

## Pinch mode (just the answer)

- Claude gives the answer cleanly and briefly.
- One-line "why this works" at the end.
- No long explanation unless asked.
- No guilt-tripping.
- Best for: late-night unblocking, scratch work, when you already understand and just need the result.

**Trigger:** `pinch mode`, `just tell me`, `I'm tapped`, `I just need the answer`, `quick`.

## Auto-detect

Claude reads the room. Phrases that auto-flip the mode:

| You say | Claude flips to |
|---|---|
| "Help me understand…" | Tutor |
| "I'm exhausted" / "I'm tapped" | Pinch |
| "What does X mean?" | Buddy |
| "Why does X work?" | Tutor (or buddy if you're clearly tired) |
| "Just give me the answer" | Pinch |

## Escalation rule

If you ask the same question twice and tutor mode isn't getting you there, Claude escalates to buddy mode without making you ask. The Socratic method is a tool, not a religion.

## Other useful commands

- `quiz me on X` — generate practice questions on a topic
- `check my work` — review what you wrote, flag issues, don't fix them
- `explain like I'm a PM` — analogy-heavy explanation in business/product terms
- `summarize this lecture` — condense a slide deck into the key takeaways
- `cheat sheet for X` — generate a one-page reference
- `cite this session` — produce a citation block for AI assistance during the session
