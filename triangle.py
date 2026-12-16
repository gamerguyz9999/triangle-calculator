import math


def ask(prompt):
    """Keep asking until the user enters a positive number."""
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("  Please enter a number greater than 0.")
        except ValueError:
            print("  That's not a number, try again.")


def show(a, b, c):
    angle_a = math.degrees(math.atan2(a, b))  # angle opposite side a
    angle_b = math.degrees(math.atan2(b, a))  # angle opposite side b
    print("\n--- Results ---")
    print(f"Side a:       {a:.4f}")
    print(f"Side b:       {b:.4f}")
    print(f"Hypotenuse c: {c:.4f}")
    print(f"Angle A (opposite a): {angle_a:.2f} degrees")
    print(f"Angle B (opposite b): {angle_b:.2f} degrees")
    print("Right angle C:        90.00 degrees")
    print("---------------\n")


def from_two_legs():
    a = ask("Enter leg a: ")
    b = ask("Enter leg b: ")
    c = math.hypot(a, b)
    show(a, b, c)


def from_leg_and_hypotenuse():
    a = ask("Enter the known leg: ")
    c = ask("Enter the hypotenuse: ")
    if a >= c:
        print("  The hypotenuse must be longer than the leg.\n")
        return
    b = math.sqrt(c**2 - a**2)
    show(a, b, c)


def main():
    print("Right Triangle Calculator")
    while True:
        print("1) I have two legs -> find hypotenuse and angles")
        print("2) I have one leg and the hypotenuse -> find the other leg and angles")
        print("3) Quit")
        choice = input("Choose 1, 2, or 3: ").strip()
        if choice == "1":
            from_two_legs()
        elif choice == "2":
            from_leg_and_hypotenuse()
        elif choice == "3":
            break
        else:
            print("  Please choose 1, 2, or 3.\n")


if __name__ == "__main__":
    main()
