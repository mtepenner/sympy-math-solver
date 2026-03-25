# SymPy Math Solver

## Description
SymPy Math Solver is a lightweight, interactive command-line Python application designed to help users quickly evaluate mathematical expressions. By leveraging the SymPy library, the script parses string-based math problems and provides immediate calculations, including algebraic solutions, derivatives, and integrals.

## Table of Contents
- [Features](#features)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)

## Features 🚀
* **Expression Parsing:** Converts standard string inputs (e.g., `x**2 + 5*x + 6`) into readable SymPy mathematical expressions.
* **Equation Solving:** Automatically evaluates the inputted expression by setting it to zero and solving for `x`.
* **Calculus Operations:** Instantly computes and displays the derivative and the indefinite integral (with respect to `x`) of the given expression.
* **Interactive CLI:** Provides an easy-to-use continuous prompt for entering new mathematical expressions directly from the terminal.

## Technologies Used
* **Python 3.x**
* **SymPy:** Python library for symbolic mathematics.

## Installation 🛠️

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/mtepenner/ai-math-solver.git](https://github.com/mtepenner/ai-math-solver.git)
   cd ai-math-solver
   ```

2. **Install the required dependencies:**
   Ensure you have Python installed, then install `sympy`:
   ```bash
   pip install sympy
   ```

## Usage 💡

Run the main script from your terminal:

```bash
python main.py
```

Upon running, you will be prompted to enter a mathematical expression. Ensure you use standard Python/SymPy operators (e.g., use `*` for multiplication and `**` for exponents).

**Example Interaction:**
```text
AI Math Solver (SymPy Edition)
Enter a math expression (e.g., x**2 + 5*x + 6)
> x**2 + 2*x - 8
--- Solving: x**2 + 2*x - 8 ---
Solutions for x: [-4, 2]
Derivative: 2*x + 2
Integral: x**3/3 + x**2 - 8*x + C
```

## Contributing 🤝
Contributions, issues, and feature requests are welcome! Feel free to check the issues page if you want to contribute. 
1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

