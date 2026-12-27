import unittest

from environment import Action, transition


class EnvironmentTest(unittest.TestCase):
    def test_transition_table(self):
        cases = (
            (0, Action.LEFT, 0),
            (0, Action.RIGHT, 1),
            (1, Action.LEFT, 0),
            (1, Action.RIGHT, 2),
            (2, Action.LEFT, 2),
            (2, Action.RIGHT, 2),
        )
        for position, action, expected in cases:
            with self.subTest(position=position, action=action):
                self.assertEqual(transition(position, action), expected)
