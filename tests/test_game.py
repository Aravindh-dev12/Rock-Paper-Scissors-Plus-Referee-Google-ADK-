import unittest
from game_state import GameState
import tools
class TestRPSPlus(unittest.TestCase):
    def test_validate_move_basic(self):
        s = GameState()
        self.assertEqual(tools.validate_move(s, "rock"), "rock")
        self.assertEqual(tools.validate_move(s, " PAPER "), "paper")
        self.assertEqual(tools.validate_move(s, "invalidmove"), None)
    def test_bomb_usage_once(self):
        s = GameState()
        mv = tools.validate_move(s, "bomb")
        self.assertEqual(mv, "bomb")
        res = tools.resolve_round(s, mv, "rock")
        self.assertEqual(res, "user")
        self.assertTrue(s.user_bomb_used)
        mv2 = tools.validate_move(s, "bomb")
        self.assertIsNone(mv2)
    def test_resolve_round_rules(self):
        s = GameState()
        self.assertEqual(tools.resolve_round(s, "rock", "scissors"), "user")
        self.assertEqual(tools.resolve_round(s, "paper", "scissors"), "bot")
        self.assertEqual(tools.resolve_round(s, "bomb", "paper"), "user")
        s2 = GameState()
        self.assertEqual(tools.resolve_round(s2, None, "rock"), "bot")
    def test_full_game_three_rounds(self):
        s = GameState()
        tools.update_game_state(s, "rock", "scissors", "user")
        tools.update_game_state(s, "paper", "paper", "draw")
        tools.update_game_state(s, "scissors", "rock", "bot")
        self.assertTrue(s.is_over())
        self.assertEqual(s.round, 4)
        self.assertEqual(s.user_score, 1)
        self.assertEqual(s.bot_score, 1)
    def test_invalid_input_consumes_round(self):
        s = GameState()
        res = tools.resolve_round(s, None, "rock")
        self.assertEqual(res, "bot")
if __name__ == "__main__":
    unittest.main()
