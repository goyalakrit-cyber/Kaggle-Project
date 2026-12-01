# ArcadeLab — Offline Browser Agent

A working benchmark dashboard for an offline browser game agent across **32
games and 10 genres**: platform, shooter, puzzle, racing, sports, arcade,
strategy, rhythm, fighting, and adventure.

The page includes genre filtering, game selection, offline agent controls,
environment-run simulation, score tracking, and genre coverage.

## Run offline on localhost

The game is self-contained and served with Python's standard library; this
local mode needs no package install or internet connection.

On Windows, double-click `run_local.bat`. Or run:

```bash
python run_local.py
```

Then open **http://127.0.0.1:8000/**. Stop the server with `Ctrl+C`.

To run the optional Streamlit wrapper instead:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The standalone game is `index.html`.
