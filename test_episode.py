import unittest

from environment import Action
from episode import run_episode


class EpisodeTest(unittest.TestCase):
    def test_goal_stops_before_remaining_actions(self):
        actions = iter((Action.LEFT, Action.RIGHT, Action.RIGHT, Action.LEFT))
        result = run_episode(actions, move_limit=5)

        self.assertEqual(result.trace, [
            (0, Action.LEFT, 0),
            (0, Action.RIGHT, 1),
            (1, Action.RIGHT, 2),
        ])
        self.assertEqual(result.move_count, 3)
        self.assertTrue(result.reached_goal)
        self.assertEqual(next(actions), Action.LEFT)

    def test_move_limit_stops_before_goal(self):
        actions = iter((Action.LEFT, Action.RIGHT, Action.RIGHT))
        result = run_episode(actions, move_limit=2)

        self.assertEqual(result.trace, [(0, Action.LEFT, 0), (0, Action.RIGHT, 1)])
        self.assertEqual(result.move_count, 2)
        self.assertFalse(result.reached_goal)
        self.assertEqual(next(actions), Action.RIGHT)

    def test_goal_reached_on_last_allowed_move(self):
        result = run_episode([Action.RIGHT, Action.RIGHT], move_limit=2)

        self.assertTrue(result.reached_goal)
        self.assertEqual(result.move_count, 2)

    def test_script_can_end_before_goal_or_limit(self):
        result = run_episode([Action.RIGHT], move_limit=3)

        self.assertEqual(result.trace, [(0, Action.RIGHT, 1)])
        self.assertEqual(result.move_count, 1)
        self.assertFalse(result.reached_goal)

    def test_no_moves_when_script_is_empty_or_limit_is_zero(self):
        for actions, move_limit in (([], 3), ([Action.RIGHT], 0)):
            with self.subTest(actions=actions, move_limit=move_limit):
                result = run_episode(actions, move_limit)

                self.assertEqual(result.trace, [])
                self.assertEqual(result.move_count, 0)
                self.assertFalse(result.reached_goal)
