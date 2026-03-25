import sympy as sp

def solve_math(problem_str):
    try:
        # Define common symbols
        x, y, z = sp.symbols('x y z')
        
        # This parses a string into a SymPy expression
        # Example: "x**2 + 2*x - 8"
        expression = sp.sympify(problem_str)
        
        print(f"--- Solving: {expression} ---")
        
        # 1. Try to solve as an equation (setting it to 0)
        solutions = sp.solve(expression, x)
        print(f"Solutions for x: {solutions}")
        
        # 2. Show the Derivative
        derivative = sp.diff(expression, x)
        print(f"Derivative: {derivative}")
        
        # 3. Show the Integral
        integral = sp.integrate(expression, x)
        print(f"Integral: {integral} + C")

    except Exception as e:
        print(f"Error: Could not parse problem. Make sure to use '*' for multiplication.")
        print(f"Details: {e}")

if __name__ == "__main__":
    print("AI Math Solver (SymPy Edition)")
    print("Enter a math expression (e.g., x**2 + 5*x + 6)")
    user_input = input("> ")
    solve_math(user_input)
