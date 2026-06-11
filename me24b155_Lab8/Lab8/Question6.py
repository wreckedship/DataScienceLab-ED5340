import numpy as np
import matplotlib.pyplot as plt

def differentiate_polynomial(coeffs):
    derivative = []
    for i, coeff in enumerate(coeffs):
        power = len(coeffs) - 1 - i
        if power > 0:
            derivative.append(coeff * power)
    return derivative

def evaluate_poly(coeffs, x):
    val = 0
    deriv_val = 0
    n = len(coeffs) - 1
    for i, coeff in enumerate(coeffs):
        power = n - i
        val += coeff * (x ** power)
        if power > 0:
            deriv_val += (coeff * power) * (x ** (power - 1))
    return val, deriv_val

def newton_raphson(coeffs, guess, tolerance=1e-7, max_iterations=100):
    x = guess
    for _ in range(max_iterations):
        f_x, df_x = evaluate_poly(coeffs, x)

        if abs(df_x) < 1e-12:
            return None

        next_x = x - f_x / df_x

        if abs(next_x - x) < tolerance:
            return next_x
        x = next_x
    return x

coeff = [1, -6, 9, 1]

deriv_coeffs = differentiate_polynomial(coeff)
print(f"Derivative coefficients: {deriv_coeffs}")

root1 = newton_raphson(deriv_coeffs, guess=0.5)
root2 = newton_raphson(deriv_coeffs, guess=4.0)

print(f"Root 1: {root1:.4f}")
print(f"Root 2: {root2:.4f}")

def differentiate_twice(coeffs):
    first = differentiate_polynomial(coeffs)
    second = differentiate_polynomial(first)
    return second

second_deriv_coeffs = differentiate_twice(coeff)
print(f"Second derivative coefficients: {second_deriv_coeffs}")

#second derivative test
def classify_point(second_deriv_coeffs, x):

    second_val = evaluate_poly(second_deriv_coeffs, x)[0]

    if second_val > 0:
        return "Local Minimum"
    elif second_val < 0:
        return "Local Maximum"
    else:
        return "Inflection Point"

print(f"The root at {root1 } is {classify_point(second_deriv_coeffs, root1)}")
print(f"The root at {root2 } is {classify_point(second_deriv_coeffs, root2)}")


x = np.linspace(-5, 5, 400)
def eval_y(evaluate_poly,z):
    y_val = evaluate_poly(coeff, z)[0]
    return y_val

y = [eval_y(evaluate_poly, val) for val in x]

plt.figure()
plt.plot(x, y)
plt.scatter([root1, root2], [eval_y(evaluate_poly, root1), eval_y(evaluate_poly, root2)])
plt.title("Function Visualization")
plt.show()