
# OODA simulation

I'm learning discrete mathematics, game theory, and how to decide what to build first in a software project. The goal is to compare an OODA agent with a baseline, such as a random agent, in the same environment.

## How we decide what to build

I choose the next module. Before any implementation, the assistant explains what question the module answers, what it depends on, what it makes possible, and how we could check it by hand. If more than one direction makes sense, we compare the options and their tradeoffs. Then I pick one. We build and test just that module, and pause so I can study it before choosing again.

## Direction, not a fixed roadmap

1. **Define the world.** The three-state corridor in `environment.py` defines the legal actions and what happens after each one. We can check all six state–action pairs by hand.
2. **Make a run inspectable.** A scripted episode runner would apply those same rules repeatedly and record each move. Known actions give us a known result before we introduce agents or randomness.
3. **Decide what a fair comparison means.** Before comparing agents, agree on the starting conditions, stopping rules, and what to measure. One candidate is how often each agent reaches the goal within the same move limit.
4. **Establish a baseline, then compare.** Measure a simple agent first, then run the OODA agent under the same conditions. The corridor can help verify the setup; a result there alone doesn't establish which agent is better in general.

These are dependencies, not a required implementation order. For example, we can decide what to measure before writing the runner if that decision would change what it needs to record.

## Proposed next module: scripted episodes

A scripted episode would start at `START` and use `transition` for each supplied action, passing the resulting state into the next step. It would stop at `GOAL`, at the move limit, or when the script runs out, whichever happens first. The runner would report the move count, whether the goal was reached, and a trace of `(previous position, action, resulting position)` entries.

Count each applied action as one move, even when the position doesn't change. Keep goal completion separate from move count: a run that ends without reaching the goal isn't better just because it used fewer moves. For a future agent comparison, give each agent the same starting conditions and move limit. Compare success rates, and compare moves to goal among successful runs.

Check a script by hand: `LEFT, RIGHT, RIGHT` reaches the goal in three moves with a limit of three or more, including the first move into the wall. With a two-move limit, it stops at position `1` without reaching the goal.
