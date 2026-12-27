import unittest

from environment import Action
from episode import run_episode, run_rule_episode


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


class RuleEpisodeTest(unittest.TestCase):
    def test_rule_chooses_from_current_position(self):
        def choose_action(position):
            return Action.RIGHT if position == 0 else Action.LEFT

        result = run_rule_episode(choose_action, move_limit=3)

        self.assertEqual(result.trace, [
            (0, Action.RIGHT, 1),
            (1, Action.LEFT, 0),
            (0, Action.RIGHT, 1),
        ])
        self.assertEqual(result.move_count, 3)
        self.assertFalse(result.reached_goal)

    def test_goal_stops_before_rule_is_asked_again(self):
        def choose_action(position):
            return {0: Action.RIGHT, 1: Action.RIGHT}[position]

        for move_limit in (2, 5):
            with self.subTest(move_limit=move_limit):
                result = run_rule_episode(choose_action, move_limit)

                self.assertTrue(result.reached_goal)
                self.assertEqual(result.move_count, 2)

    def test_zero_limit_does_not_ask_rule_for_an_action(self):
        def choose_action(position):
            self.fail("The rule was called with no moves available")

        result = run_rule_episode(choose_action, move_limit=0)

        self.assertEqual(result.trace, [])
        self.assertEqual(result.move_count, 0)
        self.assertFalse(result.reached_goal)

    def test_negative_limit_is_rejected_for_both_runners(self):
        with self.assertRaises(ValueError):
            run_episode([], move_limit=-1)
        with self.assertRaises(ValueError):
            run_rule_episode(lambda position: Action.RIGHT, move_limit=-1)
