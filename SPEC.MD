# 1D Elastic Collision Simulator

## Overview
A real-time physics simulation built using Python, Pygame, and NumPy that demonstrates 1D elastic collisions between two rectangular blocks.

The simulator visualizes:
- Velocity changes
- Momentum conservation
- Kinetic energy conservation
- Real-time collision behavior

---

# Features

- Two movable rectangular blocks
- User-defined mass and velocity
- Real-time collision simulation
- Dynamic display of:
  - Velocity
  - Momentum
  - Kinetic Energy
- Pause and reset functionality
- Frame-independent movement

---

# Tech Stack

- Python
- Pygame
- NumPy

---

# Physics Model

## Momentum Conservation

\[
m_1u_1 + m_2u_2 = m_1v_1 + m_2v_2
\]

## Elastic Collision Equations

### Final Velocity of Block 1

\[
v_1 = \frac{(m_1-m_2)u_1 + 2m_2u_2}{m_1+m_2}
\]

### Final Velocity of Block 2

\[
v_2 = \frac{(m_2-m_1)u_2 + 2m_1u_1}{m_1+m_2}
\]

---

# System Architecture

```text
Main Loop
│
├── Event Handling
├── Physics Update
├── Collision Detection
├── Collision Resolution
└── Rendering
```

---

# Core Components

## Block Class
Stores:
- Position
- Velocity
- Mass
- Dimensions

Handles:
- Movement updates
- Rendering

## Physics Engine
Handles:
- Collision detection
- Velocity calculations
- Momentum calculations

## Renderer
Handles:
- Drawing blocks
- Displaying simulation data
- UI updates

---

# Collision Detection

Collision occurs when the rectangles overlap horizontally.

```python
rect1.colliderect(rect2)
```

---

# Position Update

```python
x += velocity * dt
```

Where:
- `x` = position
- `velocity` = horizontal velocity
- `dt` = delta time

---

# Folder Structure

```text
collision_simulator/
│
├── main.py
├── block.py
├── physics.py
├── renderer.py
├── constants.py
│
├── assets/
│   └── fonts/
│
└── README.md
```

---

# Future Improvements

- Multiple blocks
- Inelastic collisions
- Wall collisions
- Graph visualization
- Adjustable coefficient of restitution

---

# Project Goal

To build a clean, interactive physics simulator demonstrating real-time collision mechanics and conservation laws using Python.