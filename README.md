# Ball Trajectory Estimator

A Python program that estimates the distance a ball will travel given initial speed and launch angle, with a visual plot of the trajectory path.

## Features

- **Projectile motion** – Uses standard physics equations (no air resistance in the base model)
- **Mass-based simple drag** – Heavier objects travel farther (light objects are penalized by a scale factor)
- **2D wind** – Optional horizontal (tailwind/headwind) and vertical (updraft/downdraft) wind components
- **Airtime breakdown** – Time to apex, descent time, and total airtime
- **Trajectory plot** – Saves `ball_trajectory.png` with launch point, landing point, and max height

## Requirements

- Python 3.8+
- numpy >= 1.20.0
- matplotlib >= 3.5.0

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python ball_trajectory.py
```

You will be prompted for:

1. **Initial speed** (m/s) – e.g., 20
2. **Launch angle** (degrees, 0–90) – e.g., 45
3. **Mass** (kg) – e.g., 0.15 for a baseball
4. **Include wind?** (y/n) – If yes, enter horizontal and vertical wind speeds (m/s)

Results and the trajectory plot are displayed after each run.

## Example Output

For 20 m/s at 45° with no wind:

- Distance traveled: ~40.8 m
- Maximum height: ~10.2 m
- Time to apex: ~1.44 s
- Total airtime: ~2.88 s

## Physics Model

- **Horizontal motion:** `x = (vx + wind_x) * t`
- **Vertical motion:** `y = (vy + wind_y) * t - 0.5 * g * t²`
- **Flight time:** `2 * vy_eff / g` (where `vy_eff = vy + wind_y`)
- **Simple drag:** All distances and times are scaled by `mass / (mass + 0.05)` to approximate air resistance

## License

MIT
