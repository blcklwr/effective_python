import argparse
import sympy as sp

# Argparse block
parser = argparse.ArgumentParser()

parser.add_argument("function", type=str, help="Function")
parser.add_argument("--x0", type=float, default=0.0, help="Start point")
parser.add_argument("--h", type=float, default=0.0001, help="Differentiation step size")
parser.add_argument("--steps", type=int, default=10, help="Max number of steps")
parser.add_argument("--eps", type=float, default=1e-10, help="Tolerance")

args = parser.parse_args()

function = args.function
x0 = args.x0
h = args.h
steps = args.steps
eps = args.eps

# Newton method
x = sp.Symbol("x")

f = sp.lambdify(x, sp.sympify(function), "math")

if h <= 0 or eps <= 0 or steps <= 0:
    raise ValueError("Parameters must be positive")


def derivative(x):
    return (f(x + h) - f(x - h)) / (2 * h)


for i in range(steps):
    fx = f(x0)

    if abs(fx) < eps:
        print("Root found:", x0)
        break

    df = derivative(x0)

    if abs(df) < 1e-12:
        print("Derivative is close to zero")
        break

    x0 = x0 - fx / df

    print(f"Iteration {i + 1}: x = {x0}")

    if abs(f(x0)) < eps:
        print("Root found:", x0)
        break

else:
    print("Required accuracy was not achieved")
