# Vision

A problem-solving skill for AI agents that simulates several possible futures for every solution, throws away the ones that fail, and keeps the one that still holds when things go wrong.

> A model that only learns from what happened averages away everything it cannot see. Vision gives the unseen a name, the **disturbance**, and tests every plan against it.

Vision is not infallible, and it never claims to be: it can only simulate the futures it can imagine. What it aims for is to be hard to surprise, and to say honestly how sure it is.

## How it works

1. **Frame** the problem: goal, measurable success criterion, constraints, facts versus assumptions.
2. **Map the disturbance**: what can change the outcome that nobody sees or controls, always including "what I did not imagine".
3. **Generate** at least three genuinely different strategies, plus "do nothing" as a baseline.
4. **Simulate** at least five futures per strategy: base, adverse, very adverse, favourable, single shock, and a pre-mortem.
5. **Discard** anything with irreversible downside or that fails in most futures; repair the survivors; choose the most **robust**, not the most optimistic.
6. **Measure the disturbance** of the choice: how much luck it depends on, the early signals that tell you which future you are in, and what would change its mind.
7. **Verify against reality**: redo the maths with code, check sources, propose a cheap experiment.

After the outcome is known, Vision classifies the gap as a **plan error** (fix the method) or **disturbance** (add the missing factor to the map). Over time, failures become data instead of just losses.

Two modes: **quick** (one answer, default) and **full** (independent subagents simulate each strategy, plus a devil's advocate that looks for the future that breaks them all).

## Install

Vision is a plain [Agent Skill](https://docs.claude.com/en/docs/claude-code/skills): one Markdown file.

**Claude Code, for every project:**

```bash
git clone https://github.com/mosuletfrancesco7/vision-skill.git
cp -r vision-skill/skills/vision ~/.claude/skills/
```

**Claude Code, for one project:** copy `skills/vision` into that project's `.claude/skills/`.

**Other agents:** the method in [`skills/vision/SKILL.md`](skills/vision/SKILL.md) is plain text; paste it into your agent's instructions.

## Use

```
/vision My afternoon sales dropped 30% since a chain opened nearby. Budget 1,500 EUR, 3 months.
```

or write "vision" followed by the problem. Write "vision full" for decisions that are expensive or hard to undo.

## Example

[`examples/dolce-borgo`](examples/dolce-borgo) is an invented case with a runnable simulation. It also shows Vision catching its own mistake in the verification step: the strategy that looked best on the first run fell from 68% to 26% once the maths was redone properly.

## Contributing

Ideas, worked examples on new kinds of problems, and outcome reports (prediction versus what really happened) are all welcome. Open an issue or a pull request.

## Licence

[MIT](LICENSE)

Italiano: [README.it.md](README.it.md)
