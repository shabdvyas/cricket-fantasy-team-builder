# Cricket Fantasy Team Builder

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)

Build a valid 11-player fantasy cricket team within budget using role quotas and points-per-credit value.

## Features
- Enforces real fantasy rules: 100-credit budget, WK/BAT/AR/BOWL quotas, max 7 players per real team
- Two-pass greedy selection that secures role minimums before filling by value
- Ranks players by expected points per credit, not just raw form
- Auto-picks captain (2x) and vice-captain (1.5x) and estimates total team points
- Validates the final XI against every rule before reporting

## How to run
```bash
python3 cricket_fantasy_team_builder.py
```

## Author
Shabd Vyas — AI Engineer
Website: https://shabdvyas.in
LinkedIn: https://www.linkedin.com/in/shabdvyas
