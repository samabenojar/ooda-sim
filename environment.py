from enum import Enum


START = 0
GOAL = 2


class Action(Enum):
    LEFT = -1
    RIGHT = 1


def transition(position: int, action: Action) -> int:
    """Map a state and an action to the next state.

    Valid positions are 0, 1, and 2; valid actions are Action.LEFT and
    Action.RIGHT. Moving left at the start stays at the start, and either
    action at the goal stays at the goal.
    """
    if position == GOAL:
        return GOAL
    return max(START, position + action.value)
