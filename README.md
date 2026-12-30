# Lorenz attractor

A Python simulation of the Lorenz system using Euler's method. The script computes a trajectory and plots it in 3D with Matplotlib.

## The model

The simulation uses the equations

```text
dx/dt = σ(y − x)
dy/dt = x(ρ − z) − y
dz/dt = xy − βz
```

It starts at `(1, 1, 1)` with `σ = 10`, `ρ = 28`, and `β = 8/3`. The script takes 5,000 Euler steps of size 0.01, storing 5,001 points including the initial point. These values can be changed in `Lorenz.py`.

Euler's method is a numerical approximation; the step size affects the resulting trajectory.

## Run it

You'll need Python 3, pip, and a graphical environment capable of displaying Matplotlib windows.

```bash
# From the project directory
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python Lorenz.py
```

The script prints the number of points and opens a 3D plot. Close the plot window to end the program. It does not save an image automatically.
