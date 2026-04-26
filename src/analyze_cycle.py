from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "data" / "example_cycle.csv"
RESULTS_DIR = PROJECT_ROOT / "results"

RESULTS_DIR.mkdir(exist_ok=True)


def main():
    # Load driving cycle data
    df = pd.read_csv(DATA_FILE)

    # Convert speed from km/h to m/s
    df["speed_ms"] = df["speed_kmh"] / 3.6

    # Calculate time difference
    df["dt"] = df["time"].diff()

    # Calculate acceleration
    df["acceleration_ms2"] = df["speed_ms"].diff() / df["dt"]

    # Calculate distance for each time step
    df["distance_m"] = df["speed_ms"] * df["dt"]

    # Summary results
    total_distance = df["distance_m"].sum()
    average_speed = df["speed_kmh"].mean()
    max_speed = df["speed_kmh"].max()
    max_acceleration = df["acceleration_ms2"].max()

    print("Driving Cycle Summary")
    print("---------------------")
    print(f"Total distance: {total_distance:.2f} m")
    print(f"Average speed: {average_speed:.2f} km/h")
    print(f"Maximum speed: {max_speed:.2f} km/h")
    print(f"Maximum acceleration: {max_acceleration:.2f} m/s²")

    # Plot speed profile
    plt.figure()
    plt.plot(df["time"], df["speed_kmh"])
    plt.xlabel("Time [s]")
    plt.ylabel("Speed [km/h]")
    plt.title("Driving Cycle Speed Profile")
    plt.grid(True)

    speed_plot_path = RESULTS_DIR / "speed_profile.png"
    plt.savefig(speed_plot_path)
    plt.show()

    # Plot acceleration profile
    plt.figure()
    plt.plot(df["time"], df["acceleration_ms2"])
    plt.xlabel("Time [s]")
    plt.ylabel("Acceleration [m/s²]")
    plt.title("Driving Cycle Acceleration Profile")
    plt.grid(True)

    acceleration_plot_path = RESULTS_DIR / "acceleration_profile.png"
    plt.savefig(acceleration_plot_path)
    plt.show()

    print(f"\nSpeed plot saved to: {speed_plot_path}")
    print(f"Acceleration plot saved to: {acceleration_plot_path}")


if __name__ == "__main__":
    main()