
# OODA simulation

I'm learning discrete mathematics, game theory, and how to decide what to build first in a software project. The goal is to compare an OODA agent with a baseline, such as a random agent, in the same environment.

## How we decide what to build

I choose the next module. Before proposing one, we work backward from a result we want to verify: **What can the simulation already tell us? What's missing? Which existing rule or result could we reuse?** We separate what we need from design choices such as using a separate file or keeping a full trace. If more than one direction makes sense, we compare the tradeoffs before I pick one.

### Design recipe for each module

We adapt the [function design recipe from *How to Design Programs* (§3.1)](https://htdp.org/2024-11-6/Book/part_one.html#%28part._sec~3adesign-func%29) to Python:

1. **Define the data.** Say which values are legal and what they represent. `int` is a Python type; `0`, `1`, or `2` representing a corridor position is a data definition.
2. **Write the contract.** Name the operation, describe its inputs and output, and state what it promises in one sentence.
3. **Work examples by hand.** Predict the result for an ordinary case and a boundary case before writing the body.
4. **Sketch from the data.** Identify cases to distinguish, fields to read, or a sequence to process. For each step in a sequence, ask what information must carry forward.
5. **Implement and test.** Turn the examples into tests, run them, and pause so I can study the module before choosing again.

If a needed operation doesn't exist, put its name, signature, and purpose on a wish list, as in [§3.4, From Functions to Programs](https://htdp.org/2024-11-6/Book/part_one.html#%28part._sec~3adesign%29). A real dependency is a result the operation needs, not a reason to give every function its own file.

## Direction, not a fixed roadmap

1. **Define the world.** The three-state corridor in `environment.py` defines the legal actions and what happens after each one. We can check all six state–action pairs by hand.
2. **Make a run inspectable.** The runners in `episode.py` apply those same rules repeatedly and record each move. We can supply a script or let a rule choose each move.
3. **Decide what a fair comparison means.** Before comparing agents, agree on the starting conditions, stopping rules, and what to measure. One candidate is how often each agent reaches the goal within the same move limit.
4. **Establish a baseline, then compare.** Measure a simple agent first, then run the OODA agent under the same conditions. The corridor can help verify the setup; a result there alone doesn't establish which agent is better in general.

These are dependencies, not a required implementation order. For example, we can decide what to measure before writing the runner if that decision would change what it needs to record.

## Worked example: scripted episodes

**Gap:** `transition` tells us the result of one action, but we want to measure a whole run.

**Data and contract:** `run_episode(actions, move_limit)` takes an ordered stream of actions and a nonnegative move limit. It runs from `START` until `GOAL`, the move limit, or the end of the script. The result exposes `move_count`, `reached_goal`, and a `trace` of `(previous position, action, resulting position)` entries.

**Examples:** `LEFT, RIGHT, RIGHT` reaches the goal in three moves with a limit of three. With a limit of two, it stops at position `1` after two moves without reaching the goal.

**Sketch and dependency:** The ordered actions suggest a loop that carries the current position forward. Each iteration calls `transition` to get the next position. Applying the world rule and respecting the stopping conditions are necessary; keeping the full trace is a choice that lets us diagnose individual moves. See `test_episode.py` for tests of those stopping conditions.

**Measurement:** Count each applied action as one move, even when the position doesn't change. A run that ends without reaching the goal isn't better just because it used fewer moves. Give agents the same starting conditions and move limit, then compare success rates and moves to goal among successful runs.

## Rule-driven episodes

**Gap:** A script fixes the actions in advance. A decision rule needs to see the current position before choosing a move.

**Data and contract:** `run_rule_episode(choose_action, move_limit)` takes a function from corridor position to `Action` and a nonnegative move limit. It asks for one action per move and returns the same result as the scripted runner. It never asks the rule for a move after reaching the goal or using up the move limit.

**Examples:** A rule that always chooses `RIGHT` reaches the goal in two moves with a limit of two. With a limit of zero, the rule is never called.

**Sketch and dependency:** Both runners use one loop for movement, stopping, and recording the trace. The difference is where the action comes from: the script supplies its next entry, while the rule receives the current position and selects an action. The world still decides where that action leads.
