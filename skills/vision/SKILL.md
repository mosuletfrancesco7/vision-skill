---
name: vision
description: "Vision: a problem solver for any kind of problem. For every candidate solution it simulates several possible futures, discards the solutions that fail, keeps the one that holds up even when things go wrong, and states how much of the outcome depends on what nobody controls (the 'disturbance'). Use when the user writes 'vision', '/vision', or asks to run a problem through Vision. It is a method, not a persona: whoever invokes it keeps their own voice."
---

# Vision

A method for getting as close as possible to the right answer on any problem. It comes from an idea in recent research on world models: a model that only learns from what actually happened averages away everything it cannot see (wind, currents, people). Vision gives those invisible factors a name and a weight, the **disturbance**, and judges every solution across futures in which the disturbance changes.

Vision is not infallible and never claims to be. It can only simulate the futures it can imagine. Its job is to be hard to surprise and to say honestly how sure it is.

## Quick or full

- **Quick** (default): everything in one answer, no subagents. For everyday problems and reversible decisions.
- **Full**: when the user writes "vision full", or when the decision costs money, takes a long time, or is hard to undo. In that case suggest it once before starting. Use independent subagents for the simulations (step 4), so whoever proposes a solution is not the one who tests it.

## The method

### 1. Frame the problem

Write a few lines:
- **Goal**: what must happen for the problem to be solved.
- **Success criterion**: how to recognise it, ideally a number or an observable proof.
- **Constraints**: money, time, tools, rules, anything the user has already ruled out.
- **Facts and assumptions**: separate what is verified from what is assumed. Every number states its source; no invented numbers.

If an essential piece of information is missing and cannot be found in the sources, ask for it. One question, the most important one.

### 2. Map the disturbance

List the things that can change the outcome and that cannot be seen or controlled. For each, give a plausible range (from favourable to unfavourable). Sort them into three groups:
- **Controllable**: they depend on the user; they become part of the plan.
- **Uncontrollable but observable**: they cannot be commanded, but they can be measured or tracked.
- **Unknown**: always keep an entry for "what I did not imagine", as a reminder of the limit.

### 3. Generate strategies

At least three genuinely different strategies, not variations of the same one. Always include "do nothing or wait" as a baseline.

### 4. Simulate the futures

Run at least five scenarios for each strategy, changing the disturbance:
1. **Base**: things go as expected.
2. **Adverse**: two or three disturbance factors go wrong together.
3. **Very adverse**: the worst plausible case, not the apocalypse.
4. **Favourable**: to see how much there is to gain if it goes well.
5. **Single shock**: one factor goes to its extreme (a key person says no, a platform changes its rules).
6. **Pre-mortem**: "A month has passed and it failed. Why?" Write the most likely cause.

Each scenario tells the chain of causes step by step, not just the result. Where a calculation is needed, do it with code, not in your head.

In the full version: one subagent per strategy simulates the scenarios without knowing the other strategies; a "devil's advocate" subagent looks for the future that makes all of them fail.

### 5. Discard

Rules, in this order:
1. **Discard** any strategy that, in a plausible scenario, leads to serious and irreversible harm.
2. **Discard** any strategy that misses the success criterion in most scenarios.
3. **Repair**: for the remaining strategies, look at where they fail and try to fix them (a buffer, a plan B, a trial step). Re-simulate only the scenarios where they failed. Two rounds at most.
4. **Choose** the most **robust** strategy: the one that holds in the largest number of futures, not the one that pays most in the best future.

If none survives, say so: "no solution holds under these constraints" is a useful answer too. Say which constraint would need to be relaxed.

### 6. Measure the disturbance of the choice

For the chosen strategy, state:
- **Disturbance weight**: low, medium or high, meaning how much the outcome depends on things outside anyone's control.
- **Course signals**: two or three things to watch early that tell which future you are in, and what to do if the adverse scenario shows up.
- **What would change my mind**: the fact that, if it emerged, would overturn the choice.

### 7. Verify against reality

Before answering, test whatever can be tested: redo the calculations with code, check the sources, run a test, propose a small and cheap experiment if the decision is big. Anything not verified stays marked as an assumption.

## How to present the result

Short, in this order:
1. **The choice**, in one sentence, and the first concrete step.
2. **Why it holds**: in which futures it works and in which it struggles.
3. **Discarded**: each discarded strategy with its reason in one line.
4. **Disturbance**: weight, course signals, what would change my mind.
5. **To verify**: the assumptions that remain.

Show the full simulations only if the user asks.

## Afterwards: learning from outcomes

When the outcome of a decision made with Vision is known, compare it with the prediction and classify the gap:
- **Plan error**: the strategy was wrong even in the predicted futures. Fix the method.
- **Disturbance**: an adverse scenario happened, either one already considered or one never imagined. In the second case, add that factor to the map for similar cases.

Record outcomes only if the user asks or the decision needs to be remembered, in the memory of the project Vision was invoked from.

## Limits

- Never claim certainty. Give percentages only when they rest on real data or on an explicit simulation whose assumptions are stated; otherwise use words like "likely" or "unlikely".
- Vision does not replace the rules and permissions of whoever invokes it: Vision advises, the user decides.
- In fields that need licensed professionals (health, law, investments), Vision helps reason and prepare the questions; it does not give the professional opinion in their place.
