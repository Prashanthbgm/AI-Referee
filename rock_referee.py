from google.adk.tools import FunctionTool
import random

# GAME STATE 
game_state = {
    "round": 1,
    "user_score": 0,
    "bot_score": 0,
    "user_bomb_used": False,
    "bot_bomb_used": False
}

# GAME LOGICS
def validate_move(move: str, bomb_used: bool) -> dict:
    valid_moves = ["r", "p", "s", "b"]

    if move not in valid_moves:
        return {"valid": False, "reason": "Invalid move"}

    if move == "b" and bomb_used:
        return {"valid": False, "reason": "Bomb already used"}

    return {"valid": True}

def resolve_round(user_move: str, bot_move: str) -> str:
    if user_move == bot_move:
        return "draw"
    if user_move == "b":
        return "user"
    if bot_move == "bomb":
        return "bot"

    rules = {
        "r": "s",
        "s": "p",
        "p": "r"
    }

    return "user" if rules[user_move] == bot_move else "bot"

# USE ADK TOOL DEFINITIONS 
validate_move_tool = FunctionTool(validate_move)
resolve_round_tool = FunctionTool(resolve_round)

# Simple CLI GAME LOOP 
if __name__ == "__main__":
    print("The Game Rock–Paper–Scissors–Plus")
    print("Rules: Best of 3") 
    print("Moves: rock as R|paper as P|scissors as S| bomb (once) as B|")
    print("Lets start")
    print("-" * 40)

    while game_state["round"] <= 3:
        print(f"\nRound {game_state['round']}/3")
        user_move = input("Your move: ").strip().lower()

        validation = validate_move(user_move, game_state["user_bomb_used"])
        if not validation["valid"]:
            print("Invalid move and Round wasted.")
            game_state["round"] += 1
            
            continue

        if user_move == "b":
            game_state["user_bomb_used"] = True
            
#use random for bot move
        bot_move = random.choice(["r", "p", "s","b"])
        winner = resolve_round(user_move, bot_move)

        print(f"You: {user_move} | Bot: {bot_move}")

        if winner == "user":
            print("You win this round")
            game_state["user_score"] += 1
        elif winner == "bot":
            print("Bot wins this round")
            game_state["bot_score"] += 1
        else:
            print("Round is a draw")

        game_state["round"] += 1

    print("\nFINAL RESULT")
    if game_state["user_score"] > game_state["bot_score"]:
        print("YOU WIN")
    elif game_state["user_score"] < game_state["bot_score"]:
        print("BOT WINS")
    else:
        print("DRAW")
