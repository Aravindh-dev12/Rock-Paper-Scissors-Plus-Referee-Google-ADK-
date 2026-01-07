import sys
from game_state import GameState
import tools
try:
    from google_adk_adapter import create_adk_agent
    USING_ADK = True
except Exception:
    from adk_stub import Agent
    USING_ADK = False
def explain_rules():
    lines = [
        "Rock–Paper–Scissors–Plus referee.",
        "Best of 3 rounds. Moves: rock, paper, scissors, bomb.",
        "Bomb can be used once per player and beats all moves (bomb vs bomb is draw).",
        "Invalid input wastes the round and gives the point to the bot.",
        "After 3 rounds the game ends automatically."
    ]
    print("\n".join(lines))
def prompt_move(round_num):
    try:
        return input(f"Round {round_num} — enter your move (rock/paper/scissors/bomb): ")
    except EOFError:
        print("")
        return ""
def pretty_round_output(round_num, user_move, bot_move, result):
    print(f"\nRound {round_num} result:")
    print(f" You played: {user_move}")
    print(f" Bot played: {bot_move}")
    if result == "user":
        print(" Winner: You")
    elif result == "bot":
        print(" Winner: Bot")
    else:
        print(" Winner: Draw")
def final_result(state):
    print("\nFinal score:")
    print(f" You: {state.user_score}  Bot: {state.bot_score}")
    if state.user_score > state.bot_score:
        print("Final result: You win")
    elif state.user_score < state.bot_score:
        print("Final result: Bot wins")
    else:
        print("Final result: Draw")
def main():
    state = GameState()
    if USING_ADK:
        instruction = "Act as a strict game referee for Rock–Paper–Scissors–Plus. Use the provided tools."
        try:
            adk_agent = create_adk_agent(
                name="rps_plus_referee",
                instruction=instruction,
                tools_list=[tools.validate_move, tools.bot_choose_move, tools.resolve_round, tools.update_game_state],
                model="gemini-3-flash-preview",
                description="RPS-Plus referee agent"
            )
        except Exception:
            adk_agent = None
    else:
        agent = Agent("rps_plus_referee")
        agent.register_tool(tools.validate_move)
        agent.register_tool(tools.bot_choose_move)
        agent.register_tool(tools.resolve_round)
        agent.register_tool(tools.update_game_state)
        adk_agent = None
    explain_rules()
    while not state.is_over():
        raw = prompt_move(state.round)
        user_move = tools.validate_move(state, raw)
        if user_move is None:
            bot_move = tools.bot_choose_move(state)
            result = "bot"
            state = tools.update_game_state(state, None, bot_move, result)
            pretty_round_output(state.round - 1, "invalid", bot_move, result)
            continue
        bot_move = tools.bot_choose_move(state)
        result = tools.resolve_round(state, user_move, bot_move)
        state = tools.update_game_state(state, user_move, bot_move, result)
        pretty_round_output(state.round - 1, user_move, bot_move, result)
    final_result(state)
if __name__ == "__main__":
    main()
