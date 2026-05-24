# Collision Simulator

A real-time 1D elastic collision simulator built with Python and Pygame. Two blocks bounce off each other and the walls, with collisions resolved using the standard elastic-collision equations.

## Requirements

- Python 3.13
- `pygame 2.6.1`
- `numpy 2.4.6`

The repo ships with a virtual environment at `.venv/`. To set up a fresh one:

```bash
python3 -m venv .venv
.venv/bin/pip install pygame numpy
```

## Run

The project path contains a space, so quote it:

```bash
"/Users/akshathkhanna/Desktop/Collision simulator/.venv/bin/python" src/main.py
```

Or activate the venv first:

```bash
source ".venv/bin/activate"
python src/main.py
```

## Usage

1. **Setup screen** — enter mass and velocity for each block.
   - `Tab` / `Shift+Tab` — move between fields
   - `Enter` or click **START** — begin the simulation
2. **Simulation**
   - `Space` — pause / resume
   - `R` — return to the setup screen

Mass must be positive; velocity can be negative (moves left).

## Project structure

```
src/
├── main.py       # event loop, state machine, rendering glue
├── block.py      # Block: position, velocity, mass, draw/update
├── physics.py    # collision detection, wall + block resolution
└── ui.py         # setup screen and text input fields
assets/
└── fonts/        # Orbitron variable font (optional)
SPEC.MD           # design notes
CLAUDE.md         # notes for Claude Code
```

## Physics

Elastic collision in 1D:

```
v1 = ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2)
v2 = ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2)
```

Motion is frame-independent: `x += velocity * dt`, with `dt` derived from `clock.tick(60)`.
