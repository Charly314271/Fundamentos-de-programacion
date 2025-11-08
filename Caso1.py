import cmath
import random

# --- Function Definitions ---

def get_coefficients(msg="Enter the coefficients (a, b, c) separated by spaces: "):
    try:
        a, b, c = map(float, input(msg).split())
        return a, b, c
    except:
        print("Invalid input. Try again.")
        return get_coefficients(msg)

def solve_equation(a, b, c):
    print(f"\nSolving the equation {a}x² + {b}x + {c} = 0")
    if a == 0:
        if b == 0:
            # 0x² + 0x + c = 0
            print("Not a valid equation. No solutions." if c != 0 else "All numbers are solutions (0 = 0).")
        else:
            # Linear equation: bx + c = 0
            x = -c / b
            print(f"The equation is linear. Solution: x = {x}")
    else:
        # Quadratic formula
        delta = b**2 - 4*a*c
        
        x1 = (-b + cmath.sqrt(delta)) / (2*a)
        x2 = (-b - cmath.sqrt(delta)) / (2*a)
        
        if delta > 0:
            print(f"Two real solutions: x1 = {x1.real}, x2 = {x2.real}")
        elif delta == 0:
            print(f"One double real solution: x = {x1.real}")
        else:
            print(f"Complex solutions: x1 = {x1}, x2 = {x2}")

def evaluate_function(a, b, c, N):
    y = a*N**2 + b*N + c
    print(f"For x={N}, the value of y is {y}")

def evaluate_interval(a, b, c):
    try:
        interval_points = list(map(float, input("Enter the interval endpoints [a, b] separated by a space: ").split()))
        if len(interval_points) != 2 or interval_points[0] == interval_points[1]:
            print("Invalid interval. Must provide two different numbers.")
            return
            
        lower, upper = sorted(interval_points)
        print(f"\nRandom values and their images in the interval [{lower}, {upper}]:")
        
        for _ in range(7):
            x = random.uniform(lower, upper)
            y = a*x**2 + b*x + c
            print(f"x={x:.3f} -> y={y:.3f}")
    except:
        print("Invalid input for interval.")

def calculate_symmetry_vertex(a, b, c):
    if a == 0:
        print("Not a parabola; the function is linear.")
    else:
        # Vertex x-coordinate (line of symmetry)
        x_c = -b / (2*a)
        # Vertex y-coordinate
        y_c = a*x_c**2 + b*x_c + c
        
        shape = "concave up" if a > 0 else "concave down"
        
        print(f"Line of symmetry: x = {x_c}")
        print(f"Critical point (vertex): ({x_c}, {y_c})")
        print(f"The curve is {shape}")

def tangent_slope(a, b, c):
    try:
        M = float(input("Enter the x-value to calculate the tangent slope: "))
        # Derivative of ax² + bx + c is 2ax + b
        slope = 2*a*M + b
        print(f"The slope of the tangent at x={M} is {slope}")
    except:
        print("Invalid input.")

def curve_intersection(a, b, c):
    print("\nEnter the coefficients of the second curve (a', b', c')")
    a2, b2, c2 = get_coefficients("Enter (a', b', c') separated by spaces: ")
    
    # To find intersection, set y1 = y2:
    # ax² + bx + c = a'x² + b'x + c'
    # (a - a')x² + (b - b')x + (c - c') = 0
    delta_a = a - a2
    delta_b = b - b2
    delta_c = c - c2
    
    print("\nFinding intersections by solving (a-a')x² + (b-b')x + (c-c') = 0:")
    if delta_a == 0 and delta_b == 0:
        if delta_c == 0:
            print("The curves are identical: infinite intersections.")
        else:
            print("The curves are parallel: no intersection.")
    else:
        solve_equation(delta_a, delta_b, delta_c)

# --- Main Program ---

def main():
    print("Quadratic Equation Solver: y = ax² + bx + c\n")
    a, b, c = get_coefficients()
    
    while True:
        print("""
Menu:
1. Solve the equation for y=0 (real or complex roots)
2. Evaluate the function at a number N
3. Evaluate the function at 7 random points in an interval [a, b]
4. Calculate the line of symmetry, vertex, and concavity
5. Calculate the tangent slope at a given point
6. (Optional) Find intersections with another parabola
7. Exit
""")
        choice = input("Choose an option: ")
        
        if choice == "1":
            solve_equation(a, b, c)
        elif choice == "2":
            try:
                N = float(input("Enter the value for x (N): "))
                evaluate_function(a, b, c, N)
            except:
                print("Invalid input.")
        elif choice == "3":
            evaluate_interval(a, b, c)
        elif choice == "4":
            calculate_symmetry_vertex(a, b, c)
        elif choice == "5":
            tangent_slope(a, b, c)
        elif choice == "6":
            curve_intersection(a, b, c)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()