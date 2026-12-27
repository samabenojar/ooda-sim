from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import Optional

from environment import GOAL, START, Action, transition


@dataclass
class EpisodeResult:
    reached_goal: bool
    trace: list[tuple[int, Action, int]]

    @property
    def move_count(self) -> int:
        return len(self.trace)


def run_episode(actions: Iterable[Action], move_limit: int) -> EpisodeResult:
    """Replay actions from START until the goal, script end, or move limit.

    The move limit is nonnegative. Each trace entry is
    (previous position, action, resulting position).
    """
    script = iter(actions)
    return _run_episode(lambda position: next(script, None), move_limit)


def run_rule_episode(
    choose_action: Callable[[int], Action], move_limit: int
) -> EpisodeResult:
    """Ask a rule for one action at each position until the goal or move limit.

    The rule takes the current corridor position and returns a legal action.
    The move limit is nonnegative.
    """
    return _run_episode(choose_action, move_limit)


def _run_episode(
    choose_action: Callable[[int], Optional[Action]], move_limit: int
) -> EpisodeResult:
    if move_limit < 0:
        raise ValueError("move_limit must be nonnegative")

    position = START
    trace = []
    for _ in range(move_limit):
        action = choose_action(position)
        if action is None:  # The script has no actions left.
            break
        next_position = transition(position, action)
        trace.append((position, action, next_position))
        position = next_position
        if position == GOAL:
            break
    return EpisodeResult(reached_goal=position == GOAL, trace=trace)
