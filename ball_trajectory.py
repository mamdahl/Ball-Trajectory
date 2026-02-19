"""
Ball Trajectory Estimator
Calculates the distance a ball travels and plots its trajectory given initial speed and launch angle.
Uses standard projectile motion physics with mass-based simple drag approximation
(heavier objects travel farther). Optional 2D wind (horizontal and vertical) can be enabled.
"""

import math
import numpy as np
import matplotlib.pyplot as plt

# Physical constants
GRAVITY = 9.81  # m/s²
DRAG_CHARACTERISTIC_MASS = 0.05  # kg; lighter objects penalized more

def calculate_trajectory(speed: float, angle_degrees: float, wind_x: float = 0.0, wind_y: float = 0.0,
                        mass: float = 0.15):
    """
    Calculate the trajectory of a ball given initial speed (m/s) and launch angle (degrees).
    Returns arrays of x and y positions, plus flight data.
    """
    angle_rad = math.radians(angle_degrees)
    vx = speed * math.cos(angle_rad)
    vy = speed * math.sin(angle_rad)
    
    vx_eff = vx + wind_x
    vy_eff = vy + wind_y
    
    # Time of flight: t = 2 * vy_eff / g (no arc if vy_eff <= 0)
    if vy_eff <= 0:
        time_of_flight = 0.0
        max_height = 0.0
        range_distance = 0.0
        x = np.array([0.0])
        y = np.array([0.0])
        time_to_apex = 0.0
        time_down = 0.0
        return x, y, range_distance, max_height, time_of_flight, time_to_apex, time_down
    
    time_of_flight = 2 * vy_eff / GRAVITY
    
    # Range (horizontal distance traveled)
    range_distance = vx_eff * time_of_flight
    
    # Maximum height: h = vy_eff² / (2g)
    max_height = (vy_eff ** 2) / (2 * GRAVITY)
    
    # Time to apex and descent
    time_to_apex = vy_eff / GRAVITY
    time_down = time_of_flight - time_to_apex
    
    # Generate trajectory points
    t = np.linspace(0, time_of_flight, 200)
    x = vx_eff * t
    y = vy_eff * t - 0.5 * GRAVITY * t ** 2
    
    # Simple drag approximation: heavier objects travel farther
    mult = mass / (mass + DRAG_CHARACTERISTIC_MASS)
    x *= mult
    y *= mult
    range_distance *= mult
    max_height *= mult
    time_of_flight *= mult
    time_to_apex *= mult
    time_down *= mult
    
    return x, y, range_distance, max_height, time_of_flight, time_to_apex, time_down


def plot_trajectory(x, y, range_distance, max_height, speed, angle_degrees, flight_time: float,
                    time_to_apex: float, time_down: float, wind_x: float = 0.0, wind_y: float = 0.0,
                    mass: float = 0.15):
    """Plot the ball's trajectory path."""
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.plot(x, y, color='#2563eb', linewidth=2.5, label='Trajectory')
    ax.fill_between(x, y, alpha=0.2, color='#2563eb')
    
    # Mark start and landing
    ax.scatter(0, 0, color='#16a34a', s=100, zorder=5, label='Launch')
    ax.scatter(range_distance, 0, color='#dc2626', s=100, zorder=5, label='Landing')
    
    # Mark max height point (only if there is an arc)
    if len(y) > 0 and np.max(y) > 0:
        max_idx = np.argmax(y)
        ax.scatter(x[max_idx], max_height, color='#f59e0b', s=80, zorder=5,
                   marker='^', label=f'Max height ({max_height:.1f} m)')
    
    ax.set_xlabel('Distance (m)', fontsize=12)
    ax.set_ylabel('Height (m)', fontsize=12)
    title = f'Ball Trajectory: {speed} m/s at {angle_degrees}°'
    if wind_x != 0 or wind_y != 0:
        title += f' | Wind: x={wind_x:+.1f} m/s, y={wind_y:+.1f} m/s'
    ax.set_title(title, fontsize=14)
    ax.legend(loc='upper right')
    ax.grid(True, alpha=0.3)
    pad = max(0.05 * abs(range_distance), 1)
    x_min = min(0, range_distance) - pad
    x_max = max(0, range_distance) + pad
    ax.set_xlim(x_min, x_max)
    # Axis safety: prevent y-limits from collapsing when max_height is 0
    y_max = max(max_height, 1.0)
    ax.set_ylim(-0.05 * y_max, 1.1 * y_max)
    ax.set_aspect('equal')
    
    # Add info text
    info_text = (f'Range: {range_distance:.2f} m\nMax height: {max_height:.2f} m\n'
                 f'Time to apex: {time_to_apex:.2f} s\nTime down: {time_down:.2f} s\n'
                 f'Total airtime: {flight_time:.2f} s\nMass: {mass:.2f} kg')
    if wind_x != 0 or wind_y != 0:
        info_text += f'\nWind: x={wind_x:+.1f} m/s, y={wind_y:+.1f} m/s'
    ax.text(0.02, 0.98, info_text, transform=ax.transAxes, fontsize=10,
            verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    plt.tight_layout()
    plt.savefig('ball_trajectory.png', dpi=150, bbox_inches='tight')
    plt.show()
    print(f"\nTrajectory plot saved as 'ball_trajectory.png'")


def main():
    print("Ball Trajectory Estimator")
    print("=" * 40)
    
    try:
        speed = float(input("Enter initial speed (m/s): "))
        angle = float(input("Enter launch angle (degrees, 0-90): "))
    except ValueError:
        print("Invalid input. Using defaults: 20 m/s at 45°")
        speed = 20.0
        angle = 45.0
    
    if speed <= 0 or angle <= 0 or angle >= 90:
        print("Invalid values. Using defaults: 20 m/s at 45°")
        speed = 20.0
        angle = 45.0
    
    try:
        mass = float(input("Enter mass (kg, e.g. 0.15 for baseball) [0.15]: ") or "0.15")
        if mass <= 0:
            mass = 0.15
    except ValueError:
        mass = 0.15
    
    use_wind = input("Include wind? (y/n) [n]: ").strip().lower() in ('y', 'yes')
    wind_x = 0.0
    wind_y = 0.0
    if use_wind:
        try:
            wind_x = float(input("Enter horizontal wind (m/s, + tailwind / - headwind) [0]: ") or "0")
            wind_y = float(input("Enter vertical wind (m/s, + updraft / - downdraft) [0]: ") or "0")
        except ValueError:
            print("Invalid input. Wind disabled.")
            wind_x = 0.0
            wind_y = 0.0
    
    x, y, range_dist, max_height, flight_time, time_to_apex, time_down = calculate_trajectory(
        speed, angle, wind_x, wind_y, mass
    )
    
    print(f"\n--- Results ---")
    print(f"Mass:             {mass:.2f} kg")
    print(f"Distance traveled: {range_dist:.2f} meters")
    print(f"Maximum height:   {max_height:.2f} meters")
    print(f"Time to apex:     {time_to_apex:.2f} seconds")
    print(f"Time down:        {time_down:.2f} seconds")
    print(f"Airtime (total time in air): {flight_time:.2f} seconds")
    
    plot_trajectory(x, y, range_dist, max_height, speed, angle, flight_time,
                    time_to_apex, time_down, wind_x, wind_y, mass)


if __name__ == "__main__":
    main()
