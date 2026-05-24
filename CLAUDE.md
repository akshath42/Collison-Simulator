# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project status

Early-stage scaffold. `src/main.py` currently contains only a Pygame window + event loop. The intended architecture is documented in `SPEC.MD` (1D elastic collision simulator with Block / Physics / Renderer components) but most of it is **not yet implemented** — treat `SPEC.MD` as the design target, not as a description of existing code.

## Environment

- Python 3.13 in `.venv/` (created with the system framework Python). There is no `requirements.txt`; dependencies are installed directly into the venv: `pygame 2.6.1`, `numpy 2.4.6`.
- No test suite, linter, or build step is configured yet.

## Common commands

The project path contains a space, so quote it in shell invocations.

```bash
# Run the simulator
"/Users/akshathkhanna/Desktop/Collision simulator/.venv/bin/python" src/main.py

# Install a new dependency into the venv
"/Users/akshathkhanna/Desktop/Collision simulator/.venv/bin/pip" install <pkg>
```

If you add dependencies, also add a `requirements.txt` so the environment is reproducible.

## Architecture target (from SPEC.MD)

When implementing, follow the module split in `SPEC.MD`:

- `block.py` — `Block` holds position, velocity, mass, dimensions; owns its update/render.
- `physics.py` — collision detection (rect overlap) and the 1D elastic collision resolution using the standard equations in `SPEC.MD`.
- `renderer.py` — drawing blocks and the live readouts (velocity, momentum, KE).
- `constants.py` — screen size, colors, physics constants.
- `main.py` — event loop only: events → physics update → collision detect/resolve → render, at 60 FPS via `clock.tick(60)`.

Use frame-independent motion (`x += v * dt`) rather than per-frame pixel steps — `dt` should come from `clock.tick(60) / 1000.0`.

## Notes for future changes

- The folder layout in `SPEC.MD` places modules at the repo root, but the existing `main.py` lives in `src/`. Keep new modules alongside `main.py` in `src/` unless you also move `main.py`.
- `assets/{audio,fonts,images}` exist but are empty; load paths should be relative to the repo root, not `src/`, so resolve them via `__file__` rather than CWD.
