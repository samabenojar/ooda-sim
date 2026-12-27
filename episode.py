from collections.abc import Iterable
from dataclasses import dataclass
from itertools import islice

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
    position = START
    trace = []
    for action in islice(actions, move_limit):
        next_position = transition(position, action)
        trace.append((position, action, next_position))
        position = next_position
        if position == GOAL:
            break
    return EpisodeResult(reached_goal=position == GOAL, trace=trace)
