# Rock–Paper–Scissors Plus Referee Use Google ADK

A minimal Python referee that runs a best-of-3 Rock–Paper–Scissors Plus match in a CLI loop. It enforces rules, tracks state, and provides round-by-round feedback. The project uses a local ADK shim by default and includes an adapter to plug in the real Google ADK if you install it.

## Install and run
Create and activate a virtual environment, install dependencies, and run:

```bash
python -m venv .venv
source .venv/bin/activate / .venv/Scripts/activate
pip install -r requirements.txt
python app.py
