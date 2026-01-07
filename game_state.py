from dataclasses import dataclass, field
from typing import List, Dict
@dataclass
class GameState:
    round: int = 1
    user_score: int = 0
    bot_score: int = 0
    user_bomb_used: bool = False
    bot_bomb_used: bool = False
    history: List[Dict] = field(default_factory=list)
    max_rounds: int = 3
    def is_over(self):
        return self.round > self.max_rounds
    def record_round(self, user_move, bot_move, result):
        entry = {"round": self.round, "user_move": user_move, "bot_move": bot_move, "result": result}
        self.history.append(entry)
        if result == "user":
            self.user_score += 1
        elif result == "bot":
            self.bot_score += 1
        self.round += 1
