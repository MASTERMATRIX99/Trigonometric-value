import math


def main() -> None:
    """Read an angle from the user and print sin, cos, and tan values."""
    try:
        angle_degrees = float(input("Enter an angle in degrees: "))
    except ValueError:
        print("Please enter a valid number for the angle.")
        return

    angle_radians = math.radians(angle_degrees)
    sine = math.sin(angle_radians)
    cosine = math.cos(angle_radians)

    print(f"Angle: {angle_degrees}°")
    print(f"sin: {sine:.6f}")
    print(f"cos: {cosine:.6f}")

    if math.isclose(cosine, 0.0, abs_tol=1e-12):
        print("tan: undefined (cosine is zero)")
    else:
        tangent = math.tan(angle_radians)
        print(f"tan: {tangent:.6f}")


if __name__ == "__main__":
    main()