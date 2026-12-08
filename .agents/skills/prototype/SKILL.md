---
name: prototype
description: Build a disposable experiment to answer a concrete question about behaviour, an interaction, or technical feasibility before committing to an implementation.
---

# Prototype

State the question the prototype should answer and what someone could do or observe to decide. Use the user's example when available. Ask a focused question only if the answer would change the experiment.

## Build and try it

Create a fresh scratch directory outside the product checkout. Keep the prototype and its sample data there so the whole experiment can be discarded together. Use the simplest runnable form that exercises the uncertainty: a small script for a rule or technical limit, or an interactive demo for a visual or usability choice. Simulate the surrounding system, but exercise the part the conclusion depends on.

Run the relevant scenario and inspect its result. When the question compares alternatives, try them with the same inputs and conditions. For an interaction, let the user try the options side by side or switch between them. For a rule or performance question, show the output or measurement that distinguishes the alternatives.

## Hand back the result

Give the user a link or a single command to try the prototype. Report the question, what you observed, and what remains uncertain. A preference or usability judgement stays open until the intended user has tried it.

If the result supports implementation, capture the behaviour worth keeping, a concrete acceptance example, and any shortcut that production work must replace. Put these notes in the reply so they survive disposal of the prototype. Leave the scratch files available for inspection. Proceed to a spec or production work only when requested.
