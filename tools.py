import random
VALID_MOVES = {"rock", "paper", "scissors", "bomb"}
def normalize_move(raw: str):
    if raw is None:
        return None
    s = raw.strip().lower()
    return s if s in VALID_MOVES else None
def validate_move(state, raw_input: str):
    mv = normalize_move(raw_input)
    if mv is None:
        return None
    if mv == "bomb" and state.user_bomb_used:
        return None
    return mv
def bot_choose_move(state):
    choices = ["rock", "paper", "scissors"]
    if not state.bot_bomb_used:
        if random.random() < 0.18:
            return "bomb"
    return random.choice(choices)
def beats(a: str, b: str):
    if a == b:
        return None
    if a == "bomb":
        if b == "bomb":
            return None
        return True
    if b == "bomb":
        return False
    rules = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }
    return rules.get(a) == b
def resolve_round(state, user_move, bot_move):
    if user_move is None:
        if bot_move == "bomb":
            state.bot_bomb_used = True
        return "bot"
    if user_move == "bomb":
        state.user_bomb_used = True
    if bot_move == "bomb":
        state.bot_bomb_used = True
    if user_move == bot_move:
        return "draw"
    outcome = beats(user_move, bot_move)
    if outcome is None:
        return "draw"
    return "user" if outcome else "bot"
def update_game_state(state, user_move, bot_move, result):
    state.record_round(user_move or "invalid", bot_move or "invalid", result)
    return state
