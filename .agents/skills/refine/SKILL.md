---
name: refine
description: Use when the user wants to shape a brief through an interview. Group independent questions into numbered rounds to clarify the intended outcome, scope, and signs of success.
---

# Refine a brief

Start from the request and the decisions the user has already made. Check relevant facts yourself using the conversation, project files, or other sources you can access. If different plausible answers would change the brief, ask the user to decide. Treat a recommendation as a proposal until the user accepts it or explicitly delegates the choice.

Before each round, identify what is still unknown and what each answer would change. Ask first about the uncertainty with the greatest effect on the outcome. Group questions only if their prerequisites are settled and each can be answered independently. If one answer could change whether another question is needed, how to frame it, or which options make sense, defer that question. A single ready decision makes a complete round.

Start every round with a single line showing your current confidence, for example `Confidence: 70%`. Reassess confidence after each answer. It may rise, stay the same, or fall. If an answer reveals a contradiction or a new dependency, revisit the affected decisions.

Label the questions Q1, Q2, Q3, and so on so the user can reply by number. Where the evidence supports a recommendation, give it alongside the relevant question and briefly explain why. Wait for the user's answers before preparing the next round. Use those answers to drop settled issues, revisit assumptions, and decide which deferred questions are now ready.

For a large request, consider whether a smaller first delivery would give the user something useful sooner. If so, describe what they could do with it and why it is worth delivering first. When that choice is ready, include it in the round and let the user decide. Defer questions that depend on the chosen scope. Leave the technical breakdown for planning.

## When to close

Continue for as many rounds as needed. Close only at 95% confidence or higher, when the goal, scope, and observable sign of success are clear. Internally check that each decision affecting them is grounded in a user answer, a verified fact, or an explicit delegation. If a plausible alternative would change the delivery and the evidence leaves the choice open, ask about it even if confidence is already high.

At every closure, show the final confidence on its own line and go straight to the restatement from [in-your-own-words](../in-your-own-words/SKILL.md). Include the resulting restatement directly in that same reply, in the user's language, and leave room for correction. No separate request or prior confirmation is needed.

After showing the restatement, end that same reply with one question in the user's language offering to save the agreed brief as a local Markdown specification with [To Spec](../to-spec/SKILL.md). Wait for the answer. On acceptance, apply To Spec and return its file link without asking again. A decline or silence leaves the project untouched. Incorporate any correction before documenting the brief. If the reply only corrects your reading, show the updated restatement and renew the offer once the brief is clear. Closing the interview does not authorise implementation.
