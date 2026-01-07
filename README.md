AI Game Referee – Rock–Paper–Scissors–Plus (Google ADK)

Overview:
This project implements a CLI-based AI Game Referee for an extended version of Rock–Paper–Scissors called Rock–Paper–Scissors–Plus.
The referee enforces game rules, validates user input, tracks game state across rounds, and declares a final result after exactly 3 rounds.

# Game Rules 
The game is best of 3 rounds

Valid moves:
rock as R
paper as P
scissors as S
bomb as B(only once)

# Bomb rules:

1.Each player can use bomb only once per game
2.Bomb beats all other moves
3.Bomb vs Bomb results in a draw
4.Invalid input wastes the round
5.After 3 rounds, the game ends automatically

# Final result is shown as:

User wins
Bot wins
Draw

# project Structure

AI/
│
├── venv/              # Python virtual environment
├── rock_referee.py    # Main game implementation
└── README.md          # Project documentation

⚙️ Environment Setup & Installation
1️⃣ Install Python (Important)
2️⃣ Create Project Folder - AI/venv/rock_refree.py 
3️⃣ Create and Activate Virtual Environment -- python -m venvvenv
4️⃣ Upgrade pip --- python -m pip install --upgrade pip
5️⃣ Install Google ADK - python -m pip install google-adk


▶️ How to Run the Game -- python rock_referee.py

# use statemodel and Adk

🧠 State Model

game_state = {
    "round": 1,
    "user_score": 0,
    "bot_score": 0,
    "user_bomb_used": False,
    "bot_bomb_used": False
}
State persists across turns
Easy to inspect and update
Prevents rule violations (bomb usage, max rounds)
Avoids storing state inside prompts

🛠️ Tool Design (Google ADK)

validate_move_tool = FunctionTool(validate_move)
resolve_round_tool = FunctionTool(resolve_round)

Purpose of Tools:

Formalize allowed game operations
Separate validation and resolution logic
Demonstrate correct use of ADK primitives

.

🧩 Architecture & Separation of Concerns
1️⃣ Intent Understanding

User input is normalized using .strip().lower()
Input intent is interpreted as a move choice

2️⃣ Game Logic

validate_move() enforces rules and constraints
resolve_round() determines the winner of each round

3️⃣ Response Generation

Clear round-by-round output
Explicit display of:

Round number
Moves played
Round winner
Final game result displayed after round 3

🚫 What This Project Does NOT Use

❌ Databases

❌ External APIs

❌ UI frameworks

❌ Long-running servers

The game runs entirely in a simple conversational CLI loop, as required.

🔁 Tradeoffs & Design Decisions

Bot logic is intentionally simple (random choice)
CLI-based interface chosen for clarity and reliability
ADK tools are defined explicitly but not executed by an agent runtime to avoid unnecessary complexity

🚀 Possible Improvements

If more time were available:
Add smarter bot strategy
Track bot bomb usage fully
Integrate a full ADK agent runtime
Add replay or configurable round count

Improve input intent parsing

✅ Conclusion

This project demonstrates a clean, rule-enforced, stateful conversational game referee using Python and Google ADK concepts.
It focuses on correctness, clarity, and architecture, rather than UI or overengineering, aligning directly with the evaluation criteria.
